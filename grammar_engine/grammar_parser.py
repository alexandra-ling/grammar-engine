from ast_nodes import NP, VP, Sentence, Negation
from lexicon import lexical_adjectives, lexical_verbs, past_participles


def analyze_sentence(sentence, lexicon):
    annotations = []
    tokens = sentence.split()

    for i, token in enumerate(tokens):
        clean = token.lower().strip(".,!?")

        tag = lexicon.get(clean, "UNKNOWN")

        # --------------------
        # PRIORITY RULES
        # --------------------

        # 1. lexical adjectives (boring, annoying, etc.)
        if clean in lexical_adjectives:
            tag = "ADJ"

        # 2. AUX + -ing = VERB (progressive)
        elif i > 0 and annotations[-1][1] == "AUX" and clean.endswith("ing"):
            tag = "VERB"

        # 3. default - ing = GERUND
        elif clean.endswith("ing"):
            tag = "GERUND"

        # 4. lexical verbs (non -ing ONLY)
        elif clean in lexical_verbs:
            tag = "VERB"

        annotations.append((token, tag))

    return annotations

def extract_clause_parts(sentence, lexicon):

    annotations = analyze_sentence(sentence, lexicon)
   
    #--------------------------
    # Detect Negation First
    #--------------------------
    has_negation = any(tag == "NEG" for _, tag in annotations)

    # Remove "not" from structural parsing

    annotations = [
        (tok, tag)
        for tok, tag in annotations
        if tag != "NEG"
    ]

    subject_tokens = []
    object_tokens = []
    predicate_complement = []

    aux_token = None
    verb_token = None

    
    # ----------------------------
    # PASS 1 — detect AUX and VERB separately
    # ----------------------------

    for tok, tag in annotations:

        if tag in ("MODAL", "AUX") and aux_token is None:
            aux_token = tok

        if tag == "VERB" and verb_token is None:
            verb_token = tok
    
    # ----------------------------
    # PASS 3 — subject / object split (hierarchical)
    # ----------------------------

    split_aux = None
    split_verb = None

    # find AUX boundary
    if aux_token:
        for i, (tok, tag) in enumerate(annotations):
            if tok == aux_token:
                split_aux = i
                break

    # find VERB boundary
    if verb_token:
        for i, (tok, tag) in enumerate(annotations):
            if tok == verb_token:
                split_verb = i
                break


    # SUBJECT = before AUX (or VERB if no AUX)
    if split_aux is not None:
        subject_tokens = [tok for tok, _ in annotations[:split_aux]]
    elif split_verb is not None:
        subject_tokens = [tok for tok, _ in annotations[:split_verb]]
    else:
        subject_tokens = [tok for tok, _ in annotations]


    # OBJECT = after VERB only
    if split_verb is not None:
        object_tokens = [tok for tok, _ in annotations[split_verb+1:]]
    elif split_aux is not None:
        object_tokens = [tok for tok, _ in annotations[split_aux+1:]]
    else:
        object_tokens = []
    
    # ----------------
    # PASS 4 — predicate complement (copular only)
    # ----------------
    if aux_token and not verb_token:
        predicate_complement = object_tokens
        object_tokens = []

    # ----------------
    # PASS 5 — tense/agreement
    # ----------------
    tense, aspect = detect_tense_aspect(aux_token, verb_token)

    agreement, detail, suggestion = detect_agreement(
        subject_tokens, aux_token, verb_token
    )

    verb_type = detect_verb_type(aux_token, verb_token, object_tokens, annotations)

    # ----------------
    # BUILD AST
    # ----------------

    subject_node = NP(" ".join(subject_tokens)) if subject_tokens else None
    object_node = NP(" ".join(object_tokens)) if object_tokens else None
    complement_node = NP(" ".join(predicate_complement)) if predicate_complement else None

    vp_node = VP(
        aux=aux_token,
        verb=verb_token,
        obj=object_node,
        complement=complement_node
    )

    sentence_node = Sentence(
        subject=subject_node,
        predicate=vp_node,
        tense=tense,
        aspect=aspect
    )

    # ----------------
    # APPLY NEGATION (scope rule)
    # ----------------

    if has_negation:
        sentence_node = Negation(sentence_node)

    return sentence_node

def detect_tense_aspect(aux_token, verb_token):
   """

   Determine tense and aspect using simple English rules.

   Strategy:
   - AUX drives tense
   - AUX + -ing = progressive
   - copular be = simple
   - modal = simple
   - no AUX = simple
   """

   if aux_token is None:
      return "present", "simple"
   
   aux = aux_token.lower()

   be_forms = {"am", "is", "are", "was", "were"}
   modals = {"can", "will", "may", "might", "must", "should", "could"}

   #----------------
   # Modals
   #----------------
   if aux in modals:
      return "present", "simple"
   
   #-----------------------------
   # BE + VERB-ing = progressive
   #-----------------------------
   if aux in be_forms and verb_token and verb_token.lower().endswith("ing"):
      tense = "past" if aux in {"was", "were"} else "present"
      return tense, "progressive"
   
   #----------------------
   # COPULAR BE
   #------------------------
   if aux in be_forms:
      tense = "past" if aux in {"was", "were"} else "present"
      return tense, "simple"
   
   return "unknown", "unknown"

def detect_verb_type(aux_token, verb_token, object_tokens, annotations):

    #-------------------------
    # modal + be + complement
    #-------------------------
    if aux_token and aux_token not in("is", "are", "was", "were") and not verb_token:
        return "modal-copular"
    
    #--------------------------
    # copular (be only)
    #--------------------------
    if aux_token in ("is", "are", "was", "were") and not verb_token:
        return "copular"
    
    be_forms = {"am", "is", "are", "was", "were", "be", "been", "being"}
    #-------------------------------
    # passove: be + past participle
    #-------------------------------
    if aux_token in ("was", "were") and (
        verb_token.endswith(("ed", "en")) or verb_token in past_participles
    ):

        return "passive"
    
    #--------------------------
    # lexical verbs
    #--------------------------
    if verb_token:

        if object_tokens:
            return "transitive"
        else:
            return "intransitive"
        
    return "unknown"

def infer_subject_number(subject_tokens):
    if not subject_tokens:
        return "singular", "singular"

    first = subject_tokens[0].lower()

    # Pronoun rule
    if first in ["they", "we", "you"]:
        return "plural", "plural"
    if first in ["he", "she", "it"]:
        return "singular", "singular"

    # Gerund subject rule
    if first.endswith("ing"):
        head_number = "singular"
    else:
        # Heuristic: head noun = last token
        head = subject_tokens[-1].lower()
        head_number = "plural" if head.endswith("s") else "singular"

    internal_number = "plural" if any(
        tok.lower().endswith("s") for tok in subject_tokens
    ) else "singular"

    return head_number, internal_number

def infer_verb_number(aux_token, verb_token):
    if aux_token:
        aux = aux_token.lower()
        if aux in ["is", "was"]:
            return "singular"
        elif aux in ["are", "were"]:
            return "plural"
        else:
            return "unknown"

    if verb_token:
        verb = verb_token.lower()
        return "singular" if verb.endswith("s") else "plural"

    return "unknown"


def detect_agreement(subject_tokens, aux_token, verb_token):
    head_number, _ = infer_subject_number(subject_tokens)
    verb_number = infer_verb_number(aux_token, verb_token)

    if verb_number == "unknown":
        return "UNKNOWN", "cannot infer verb number", None

    if head_number == verb_number:
        return "OK", "subject and verb agree", None

    detail = f"{head_number} subject + {verb_number} verb"

    # AUX correction
    if aux_token:
        suggested = "are" if head_number == "plural" else "is"
        return "MISMATCH", detail, suggested

    # VERB correction
    if verb_token:
        if head_number == "singular" and not verb_token.endswith("s"):
            suggested = verb_token + "s"
        elif head_number == "plural" and verb_token.endswith("s"):
            suggested = verb_token[:-1]
        else:
            suggested = verb_token

        return "MISMATCH", detail, suggested

    return "UNKNOWN", "no verb or aux found", None
