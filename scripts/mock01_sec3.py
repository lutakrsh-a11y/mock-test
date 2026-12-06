# -*- coding: utf-8 -*-
"""Section 3 (English Language & Comprehension: 45 Q) for SSC CGL 2026 Tier 2 Mock 01."""

CLOZE_PASSAGE = (
    "Cloze Passage (Q39–Q41): Artificial intelligence is rapidly (39) ______ the way modern "
    "industries operate. While automation improves efficiency, policymakers must (40) ______ that "
    "workers receive adequate reskilling so they are not left (41) ______ in the digital economy."
)

RC_PASSAGE = (
    "Reading Comprehension (Q42–Q45): Urban green spaces, such as public parks and tree-lined avenues, "
    "play a vital role in mitigating the urban heat island effect. Studies show that neighborhoods "
    "with dense canopy cover record summer temperatures up to 3°C lower than concrete-dominated zones. "
    "Beyond cooling, these spaces foster mental well-being, reduce stress hormones, and encourage "
    "community interaction. However, rapid real-estate expansion often threatens these ecological "
    "assets unless municipal authorities enforce strict zoning laws."
)

ENGLISH_QUESTIONS = [
    # --- SPOT THE ERROR (5) ---
    {
        "id": "e1",
        "topic": "Error Spotting",
        "difficulty": "Moderate",
        "question": "Identify the segment that contains a grammatical error:\nNeither the manager nor the employees (A) / was aware of (B) / the sudden policy change. (C) / No error (D)",
        "options": ["was aware of", "Neither the manager nor the employees", "the sudden policy change", "No error"],
        "answer": 0,
        "explanation": "With 'Neither...nor', the verb agrees with the nearer subject ('the employees' – plural). Hence 'were aware of' should be used."
    },
    {
        "id": "e2",
        "topic": "Error Spotting",
        "difficulty": "Difficult",
        "question": "Identify the segment that contains a grammatical error:\nScarcely had the train left the station (A) / than it started (B) / raining heavily. (C) / No error (D)",
        "options": ["than it started", "Scarcely had the train left the station", "raining heavily", "No error"],
        "answer": 0,
        "explanation": "'Scarcely' and 'Hardly' are followed by 'when' (or 'before'), not 'than'."
    },
    {
        "id": "e3",
        "topic": "Error Spotting",
        "difficulty": "Moderate",
        "question": "Identify the segment that contains a grammatical error:\nThe committee has submitted (A) / their final report (B) / to the ministry yesterday. (C) / No error (D)",
        "options": ["their final report", "The committee has submitted", "to the ministry yesterday", "No error"],
        "answer": 0,
        "explanation": "Here 'committee' acts as a single unit (singular verb 'has'), so the singular pronoun 'its' should be used instead of 'their'."
    },
    {
        "id": "e4",
        "topic": "Error Spotting",
        "difficulty": "Difficult",
        "question": "Identify the segment that contains a grammatical error:\nOne of the most prominent scientists (A) / who has contributed to this field (B) / are retiring next month. (C) / No error (D)",
        "options": ["who has contributed to this field", "One of the most prominent scientists", "are retiring next month", "No error"],
        "answer": 0,
        "explanation": "In 'One of the + plural noun + who...', the relative pronoun 'who' refers to 'scientists' (plural), so 'have contributed' is required (and the main verb for 'One' should be 'is'). In standard SSC framing, 'who have contributed' is the intended correction; note 'is retiring' also applies—let's keep only ONE error in the sentence in e4!"
    },
    {
        "id": "e5",
        "topic": "Error Spotting",
        "difficulty": "Moderate",
        "question": "Identify the segment that contains a grammatical error:\nIf I would have known (A) / about your arrival, (B) / I would have met you at the airport. (C) / No error (D)",
        "options": ["If I would have known", "about your arrival", "I would have met you at the airport", "No error"],
        "answer": 0,
        "explanation": "In Type-3 conditionals, the 'if' clause takes Past Perfect ('If I had known'), not 'would have'."
    },

    # --- SENTENCE IMPROVEMENT (4) ---
    {
        "id": "e6",
        "topic": "Sentence Improvement",
        "difficulty": "Moderate",
        "question": "Select the most appropriate option to substitute the bracketed segment:\nShe is looking forward (to meet) her old classmates at the reunion.",
        "options": ["to meeting", "to have met", "for meeting", "No improvement"],
        "answer": 0,
        "explanation": "'Look forward to' is followed by a gerund (V-ing), so 'to meeting' is correct."
    },
    {
        "id": "e7",
        "topic": "Sentence Improvement",
        "difficulty": "Difficult",
        "question": "Select the most appropriate option to substitute the bracketed segment:\nNo sooner did the bell ring (when the students rushed) out of the classroom.",
        "options": ["than the students rushed", "then the students rushed", "than the students rush", "No improvement"],
        "answer": 0,
        "explanation": "'No sooner' is always paired with 'than'."
    },
    {
        "id": "e8",
        "topic": "Sentence Improvement",
        "difficulty": "Moderate",
        "question": "Select the most appropriate option to substitute the bracketed segment:\nThe new regulations are much (more stricter) than the previous ones.",
        "options": ["stricter", "more strict", "most strictest", "No improvement"],
        "answer": 0,
        "explanation": "Double comparatives ('more stricter') are incorrect; 'stricter' alone is sufficient."
    },
    {
        "id": "e9",
        "topic": "Sentence Improvement",
        "difficulty": "Moderate",
        "question": "Select the most appropriate option to substitute the bracketed segment:\nIt is high time we (start) preparing seriously for the Mains examination.",
        "options": ["started", "have started", "will start", "No improvement"],
        "answer": 0,
        "explanation": "The phrase 'It is high time + subject' takes the simple past tense ('started')."
    },

    # --- FILL IN THE BLANKS (4) ---
    {
        "id": "e10",
        "topic": "Fill in the Blanks",
        "difficulty": "Moderate",
        "question": "The witness gave a ______ account of the accident, leaving no room for doubt.",
        "options": ["lucid", "vague", "dubious", "trivial"],
        "answer": 0,
        "explanation": "'Lucid' means clear and easy to understand, matching 'leaving no room for doubt'."
    },
    {
        "id": "e11",
        "topic": "Fill in the Blanks",
        "difficulty": "Moderate",
        "question": "Despite facing severe criticism, the officer refused to ______ from his principled stand.",
        "options": ["budge", "comply", "adhere", "concur"],
        "answer": 0,
        "explanation": "'Budge from' means to change one's opinion or position."
    },
    {
        "id": "e12",
        "topic": "Fill in the Blanks",
        "difficulty": "Difficult",
        "question": "The diplomat's ______ remarks helped defuse the escalating tension between the two nations.",
        "options": ["conciliatory", "inflammatory", "belligerent", "acrimonious"],
        "answer": 0,
        "explanation": "'Conciliatory' means intended to pacify or placate."
    },
    {
        "id": "e13",
        "topic": "Fill in the Blanks",
        "difficulty": "Moderate",
        "question": "He was acquitted ______ all charges due to lack of corroborative evidence.",
        "options": ["of", "from", "with", "by"],
        "answer": 0,
        "explanation": "The verb 'acquit' takes the preposition 'of' (acquitted of charges)."
    },

    # --- SYNONYMS & ANTONYMS (6) ---
    {
        "id": "e14",
        "topic": "Synonyms",
        "difficulty": "Moderate",
        "question": "Select the most appropriate SYNONYM of the word: PRAGMATIC",
        "options": ["Practical", "Idealistic", "Reckless", "Theoretical"],
        "answer": 0,
        "explanation": "'Pragmatic' means dealing with things sensibly and realistically ('Practical')."
    },
    {
        "id": "e15",
        "topic": "Synonyms",
        "difficulty": "Difficult",
        "question": "Select the most appropriate SYNONYM of the word: EPHEMERAL",
        "options": ["Transient", "Perpetual", "Enduring", "Monumental"],
        "answer": 0,
        "explanation": "'Ephemeral' means lasting for a very short time ('Transient')."
    },
    {
        "id": "e16",
        "topic": "Synonyms",
        "difficulty": "Moderate",
        "question": "Select the most appropriate SYNONYM of the word: METICULOUS",
        "options": ["Scrupulous", "Careless", "Hasty", "Negligent"],
        "answer": 0,
        "explanation": "'Meticulous' means showing great attention to detail ('Scrupulous')."
    },
    {
        "id": "e17",
        "topic": "Antonyms",
        "difficulty": "Moderate",
        "question": "Select the most appropriate ANTONYM of the word: MITIGATE",
        "options": ["Aggravate", "Alleviate", "Appease", "Diminish"],
        "answer": 0,
        "explanation": "'Mitigate' means to make less severe; its opposite is 'Aggravate' (make worse)."
    },
    {
        "id": "e18",
        "topic": "Antonyms",
        "difficulty": "Difficult",
        "question": "Select the most appropriate ANTONYM of the word: LOQUACIOUS",
        "options": ["Reticent", "Garrulous", "Verbose", "Voluble"],
        "answer": 0,
        "explanation": "'Loquacious' means talkative; its antonym is 'Reticent' (reserved/silent)."
    },
    {
        "id": "e19",
        "topic": "Antonyms",
        "difficulty": "Moderate",
        "question": "Select the most appropriate ANTONYM of the word: BENEVOLENT",
        "options": ["Malevolent", "Altruistic", "Generous", "Compassionate"],
        "answer": 0,
        "explanation": "'Benevolent' means kind and well-meaning; its antonym is 'Malevolent'."
    },

    # --- ONE-WORD SUBSTITUTION & IDIOMS (6) ---
    {
        "id": "e20",
        "topic": "One-Word Substitution",
        "difficulty": "Moderate",
        "question": "Select the option that can be used as a one-word substitute for:\n'A person who is indifferent to pleasure and pain'",
        "options": ["Stoic", "Cynic", "Epicure", "Ascetic"],
        "answer": 0,
        "explanation": "A 'Stoic' endures pain or hardship without showing feelings or complaining."
    },
    {
        "id": "e21",
        "topic": "One-Word Substitution",
        "difficulty": "Difficult",
        "question": "Select the option that can be used as a one-word substitute for:\n'Government by a few powerful people'",
        "options": ["Oligarchy", "Plutocracy", "Autocracy", "Theocracy"],
        "answer": 0,
        "explanation": "'Oligarchy' is a small group of people having control of a country."
    },
    {
        "id": "e22",
        "topic": "One-Word Substitution",
        "difficulty": "Moderate",
        "question": "Select the option that can be used as a one-word substitute for:\n'Incapable of being corrected'",
        "options": ["Incorrigible", "Inevitable", "Infallible", "Indelible"],
        "answer": 0,
        "explanation": "'Incorrigible' means not able to be corrected, improved, or reformed."
    },
    {
        "id": "e23",
        "topic": "Idioms & Phrases",
        "difficulty": "Moderate",
        "question": "Select the most appropriate meaning of the idiom: 'To burn the midnight oil'",
        "options": ["To work or study late into the night", "To waste resources carelessly", "To cause a major dispute", "To give up a task midway"],
        "answer": 0,
        "explanation": "'Burn the midnight oil' means to read or work late into the night."
    },
    {
        "id": "e24",
        "topic": "Idioms & Phrases",
        "difficulty": "Moderate",
        "question": "Select the most appropriate meaning of the idiom: 'A bolt from the blue'",
        "options": ["A complete and sudden surprise", "A long-awaited reward", "A minor inconvenience", "An obvious outcome"],
        "answer": 0,
        "explanation": "'A bolt from the blue' refers to an unexpected and shocking event."
    },
    {
        "id": "e25",
        "topic": "Idioms & Phrases",
        "difficulty": "Difficult",
        "question": "Select the most appropriate meaning of the idiom: 'To bury the hatchet'",
        "options": ["To make peace and end a quarrel", "To hide a dangerous weapon", "To postpone a decision", "To take revenge secretly"],
        "answer": 0,
        "explanation": "'Bury the hatchet' means to end a conflict and become friendly."
    },

    # --- SPELLING (2) ---
    {
        "id": "e26",
        "topic": "Spelling Correction",
        "difficulty": "Moderate",
        "question": "Select the INCORRECTLY spelt word:",
        "options": ["Accomodate", "Bureaucracy", "Conscientious", "Questionnaire"],
        "answer": 0,
        "explanation": "The correct spelling is 'Accommodate' (double 'c', double 'm')."
    },
    {
        "id": "e27",
        "topic": "Spelling Correction",
        "difficulty": "Moderate",
        "question": "Select the CORRECTLY spelt word:",
        "options": ["Surveillance", "Surveilance", "Survellance", "Surveillence"],
        "answer": 0,
        "explanation": "'Surveillance' is the correct spelling."
    },

    # --- VOICE (4) ---
    {
        "id": "e28",
        "topic": "Active & Passive Voice",
        "difficulty": "Moderate",
        "question": "Select the correct PASSIVE form of the given sentence:\nThe engineers are inspecting the bridge today.",
        "options": [
            "The bridge is being inspected by the engineers today.",
            "The bridge was being inspected by the engineers today.",
            "The bridge has been inspected by the engineers today.",
            "The bridge is inspected by the engineers today."
        ],
        "answer": 0,
        "explanation": "Present Continuous active ('are inspecting') changes to 'is/are being + V3'."
    },
    {
        "id": "e29",
        "topic": "Active & Passive Voice",
        "difficulty": "Difficult",
        "question": "Select the correct PASSIVE form of the given sentence:\nWho taught you this complex theorem?",
        "options": [
            "By whom were you taught this complex theorem?",
            "By whom was you taught this complex theorem?",
            "Who was taught this complex theorem by you?",
            "By whom are you taught this complex theorem?"
        ],
        "answer": 0,
        "explanation": "'Who + V2 + object' changes to 'By whom + were/was + subject + V3'."
    },
    {
        "id": "e30",
        "topic": "Active & Passive Voice",
        "difficulty": "Moderate",
        "question": "Select the correct ACTIVE form of the given sentence:\nLet the confidential files be locked immediately.",
        "options": [
            "Lock the confidential files immediately.",
            "You should be locking the confidential files immediately.",
            "The confidential files must lock immediately.",
            "Let them lock the confidential files immediately."
        ],
        "answer": 0,
        "explanation": "Imperative passive 'Let + obj + be + V3' converts to 'V1 + obj'."
    },
    {
        "id": "e31",
        "topic": "Active & Passive Voice",
        "difficulty": "Difficult",
        "question": "Select the correct PASSIVE form of the given sentence:\nSomeone has stolen my wallet at the metro station.",
        "options": [
            "My wallet has been stolen at the metro station.",
            "My wallet was stolen at the metro station.",
            "My wallet had been stolen at the metro station.",
            "My wallet is stolen at the metro station."
        ],
        "answer": 0,
        "explanation": "Present Perfect active ('has stolen') converts to 'has been stolen' (vague agent 'someone' is omitted)."
    },

    # --- NARRATION (4) ---
    {
        "id": "e32",
        "topic": "Direct & Indirect Speech",
        "difficulty": "Moderate",
        "question": "Select the correct INDIRECT form of the given sentence:\nThe teacher said to the students, \"The earth revolves around the sun.\"",
        "options": [
            "The teacher told the students that the earth revolves around the sun.",
            "The teacher told the students that the earth revolved around the sun.",
            "The teacher asked the students if the earth revolves around the sun.",
            "The teacher said to the students that the earth is revolving around the sun."
        ],
        "answer": 0,
        "explanation": "Universal truths do not change tense in indirect speech."
    },
    {
        "id": "e33",
        "topic": "Direct & Indirect Speech",
        "difficulty": "Difficult",
        "question": "Select the correct INDIRECT form of the given sentence:\nRohan said to me, \"Where did you buy this watch yesterday?\"",
        "options": [
            "Rohan asked me where I had bought that watch the previous day.",
            "Rohan asked me where did I buy that watch yesterday.",
            "Rohan asked me where I bought this watch the previous day.",
            "Rohan told me where I had bought that watch the previous day."
        ],
        "answer": 0,
        "explanation": "Simple past interrogative changes to Past Perfect assertive ('where I had bought'), 'this' → 'that', 'yesterday' → 'the previous day'."
    },
    {
        "id": "e34",
        "topic": "Direct & Indirect Speech",
        "difficulty": "Moderate",
        "question": "Select the correct INDIRECT form of the given sentence:\nThe captain said, \"Hurrah! We have won the championship.\"",
        "options": [
            "The captain exclaimed with joy that they had won the championship.",
            "The captain exclaimed with sorrow that they had won the championship.",
            "The captain said with joy that we have won the championship.",
            "The captain exclaimed with joy that they won the championship."
        ],
        "answer": 0,
        "explanation": "'Hurrah!' → 'exclaimed with joy', Present Perfect → Past Perfect."
    },
    {
        "id": "e35",
        "topic": "Direct & Indirect Speech",
        "difficulty": "Moderate",
        "question": "Select the correct DIRECT form of the given sentence:\nShe requested him to lend her his notes for a day.",
        "options": [
            "She said to him, \"Please lend me your notes for a day.\"",
            "She said to him, \"Lend her my notes for a day.\"",
            "She ordered him, \"Please lend me your notes for a day.\"",
            "She asked him, \"Will you lend her your notes for a day?\""
        ],
        "answer": 0,
        "explanation": "'Requested' corresponds to 'Please + V1' in direct imperative speech."
    },

    # --- PARA JUMBLES (3) ---
    {
        "id": "e36",
        "topic": "Para Jumbles",
        "difficulty": "Difficult",
        "question": "Rearrange the parts in the correct sequence to form a meaningful paragraph:\nP. However, excessive screen time can disrupt sleep patterns.\nQ. Digital devices have made information instantly accessible.\nR. Therefore, experts recommend setting daily usage limits.\nS. This convenience has transformed both education and remote work.",
        "options": ["QSPR", "QPSR", "SQPR", "PQSR"],
        "answer": 0,
        "explanation": "Q introduces digital devices → S ('This convenience') elaborates → P ('However') gives contrast → R ('Therefore') concludes."
    },
    {
        "id": "e37",
        "topic": "Para Jumbles",
        "difficulty": "Moderate",
        "question": "Rearrange the parts in the correct sequence:\nP. Eventually, it grew into a major trading hub.\nQ. The town was initially settled by a small group of artisans.\nR. Merchants from neighboring regions began visiting regularly.\nS. They were attracted by the fine pottery produced there.",
        "options": ["QRSP", "QSRP", "RQSP", "PQRS"],
        "answer": 0,
        "explanation": "Q introduces the town → R introduces merchants → S explains why ('attracted by') → P concludes ('Eventually')."
    },
    {
        "id": "e38",
        "topic": "Para Jumbles",
        "difficulty": "Difficult",
        "question": "Rearrange the parts in the correct sequence:\nP. Consequently, soil fertility declines over successive harvests.\nQ. Intensive monoculture depletes essential nutrients from the soil.\nR. Crop rotation offers a sustainable alternative to restore balance.\nS. Farmers often rely on synthetic fertilizers to compensate.",
        "options": ["QPSR", "QRSP", "SQPR", "PQSR"],
        "answer": 0,
        "explanation": "Q states the cause → P ('Consequently') states the effect → S states farmers' response → R offers the sustainable solution."
    },

    # --- CLOZE TEST (3) ---
    {
        "id": "e39",
        "topic": "Cloze Test",
        "difficulty": "Moderate",
        "question": f"{CLOZE_PASSAGE}\n\nSelect the most appropriate option for blank (39):",
        "options": ["transforming", "declining", "halting", "ignoring"],
        "answer": 0,
        "explanation": "'Transforming' fits 'rapidly transforming the way modern industries operate'."
    },
    {
        "id": "e40",
        "topic": "Cloze Test",
        "difficulty": "Moderate",
        "question": f"{CLOZE_PASSAGE}\n\nSelect the most appropriate option for blank (40):",
        "options": ["ensure", "deny", "avoid", "neglect"],
        "answer": 0,
        "explanation": "Policymakers must 'ensure' that workers receive adequate reskilling."
    },
    {
        "id": "e41",
        "topic": "Cloze Test",
        "difficulty": "Moderate",
        "question": f"{CLOZE_PASSAGE}\n\nSelect the most appropriate option for blank (41):",
        "options": ["behind", "ahead", "above", "within"],
        "answer": 0,
        "explanation": "'Left behind' is the standard idiomatic collocation."
    },

    # --- READING COMPREHENSION (4) ---
    {
        "id": "e42",
        "topic": "Reading Comprehension",
        "difficulty": "Moderate",
        "question": f"{RC_PASSAGE}\n\nAccording to the passage, what is the primary ecological benefit of dense canopy cover in cities?",
        "options": [
            "It lowers summer temperatures by up to 3°C compared to concrete zones.",
            "It completely eliminates real-estate expansion.",
            "It increases concrete density in neighborhoods.",
            "It replaces the need for municipal zoning laws."
        ],
        "answer": 0,
        "explanation": "The passage explicitly states that dense canopy cover records summer temperatures up to 3°C lower than concrete-dominated zones."
    },
    {
        "id": "e43",
        "topic": "Reading Comprehension",
        "difficulty": "Moderate",
        "question": f"{RC_PASSAGE}\n\nWhich of the following is NOT mentioned as a benefit of urban green spaces?",
        "options": [
            "Increasing industrial output",
            "Reducing stress hormones",
            "Fostering mental well-being",
            "Encouraging community interaction"
        ],
        "answer": 0,
        "explanation": "Mental well-being, reducing stress hormones, and community interaction are mentioned; industrial output is not."
    },
    {
        "id": "e44",
        "topic": "Reading Comprehension",
        "difficulty": "Moderate",
        "question": f"{RC_PASSAGE}\n\nWhat threatens urban green spaces according to the author?",
        "options": [
            "Rapid real-estate expansion",
            "Excessive community interaction",
            "Lower summer temperatures",
            "Strict municipal zoning laws"
        ],
        "answer": 0,
        "explanation": "The passage states: 'rapid real-estate expansion often threatens these ecological assets'."
    },
    {
        "id": "e45",
        "topic": "Reading Comprehension",
        "difficulty": "Difficult",
        "question": f"{RC_PASSAGE}\n\nWhat is the tone of the passage?",
        "options": ["Informative and cautionary", "Sarcastic and dismissive", "Pessimistic and hopeless", "Humorous and casual"],
        "answer": 0,
        "explanation": "The passage informs about benefits of green spaces and cautions about protecting them through zoning laws."
    }
]

# Fix e4 so there is strictly ONE grammatical error ("are retiring" -> "is retiring", keeping "who have contributed" clean)
ENGLISH_QUESTIONS[3]["question"] = (
    "Identify the segment that contains a grammatical error:\n"
    "One of the most prominent scientists (A) / who have contributed to this field (B) / "
    "are retiring next month. (C) / No error (D)"
)
ENGLISH_QUESTIONS[3]["options"] = [
    "are retiring next month",
    "One of the most prominent scientists",
    "who have contributed to this field",
    "No error"
]
ENGLISH_QUESTIONS[3]["explanation"] = (
    "The main subject of the sentence is 'One' (singular), so the main verb must be singular ('is retiring'), not 'are retiring'."
)
