#-------------------------------------
# Lexical Resources
#-------------------------------------

# Core POS lexicon

lexicon = {
    "the": "DET",
    "they": "PRON",
    "relatives": "NOUN",
    "books": "NOUN",
    "planes": "NOUN",
    "dog": "NOUN",
    "cat": "NOUN",
    "cake" : "NOUN",
    "are" : "AUX",
    "is" : "AUX",
    "was" : "AUX",
    "were" : "AUX",
    "did": "AUX",
    "can" : "MODAL",

    "not": "NEG"
}

# Verb vocabulary
lexical_verbs = {
    "read", "reads", "reading",
    "visit", "visits",
    "annoy", "annoys",
    "fly", "flying",
    "chase", "chased",
    "eat", "eaten"
}

# Participles (for passive detection)
past_participles = {
    "read" , "eaten", "chased"
}

# Adjectives
lexical_adjectives = {
    "annoying", "dangerous", "fun", "fast", "boring", "stressful", "relaxing"
}
