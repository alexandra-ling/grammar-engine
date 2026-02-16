from ast_nodes import Sentence, VP, NP, Negation
from grammar_parser import detect_verb_type

def extract_semantic_roles(node):

    # Negation
    if isinstance(node, Negation):
        roles = extract_semantic_roles(node.clause)
        roles["NEGATED"] = True
        return roles
    # Sentence
    if isinstance(node, Sentence):

        subject = node.subject.text if node.subject else None
        vp = node.predicate

        verb = vp.verb
        obj = vp.obj.text if vp.obj else None
        complement = vp.complement.text if vp.complement else None

        verb_type = detect_verb_type(vp.aux, vp.verb,
                                     obj.split() if obj else[],
                                     [])
        
        roles = {}

        if verb_type == "transitive":
            roles["AGENT"] = subject
            roles["ACTION"] = verb
            roles["PATIENT"] = obj

        elif verb_type == "intransitive":
            roles["AGENT"] = subject
            roles["ACTION"] = verb

        elif verb_type == "copular":
            roles["THEME"] = subject
            roles["ATTRIBUTE"] = complement
            roles["RELATION"] = "copular"

        elif verb_type == "modal-copular":
            roles["THEME"] = subject
            roles["ATTRIBUTE"] = complement
            roles["MODALITY"] = vp.aux

        elif verb_type == "passive":
            roles["PATIENT"] = subject
            roles["ACTION"] = verb
            roles["VOICE"] = "passive"

        return roles 

from world import WORLD

def evaluate_truth(roles):

    negated = roles.get("NEGATED", False)

    # Passive case
    if roles.get("VOICE") == "passive":
        subject = "someone"
        action = normalize_verb(action)

        def normalize_verb(verb):
            mapping = {
                "chased": "chase",
                "eaten": "eat"
            }
            return mapping.get(verb, verb)

        obj = roles.get("PATIENT")

        key = (subject, action, obj)

    else:
        subject = roles.get("AGENT")
        action = roles.get("ACTION")
        obj = roles.get("PATIENT")

        key = (subject, action, obj)
    
    value = WORLD.get(key, False)

    return not value if negated else value