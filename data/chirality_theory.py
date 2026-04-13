CHIRALITY_THEORY = {
    "introduction": """
 Chirality, derived from the Greek word 'cheir' meaning 'hand', refers to a property of asymmetry. A chiral molecule is one that cannot be superimposed on its mirror image, just as your left hand cannot be superimposed on your right hand by any rotation or translation.

In chemistry, chirality is fundamental to understanding molecular recognition, drug action, and biological activity. Many drug molecules are chiral, and often only one enantiomer (mirror image form) possesses the desired therapeutic effect while the other may be inactive or even harmful.
    """,
    "chiral_center_definition": """
A chiral center is typically a carbon atom bonded to four different substituents. This carbon atom is also called a stereogenic center or asymmetric carbon. When a carbon atom is bonded to four different groups, it creates two possible spatial arrangements (enantiomers) that are non-superimposable mirror images of each other.
    """,
    "chiral_center_conditions": """
For a carbon atom to be a chiral center, it must meet these conditions:
1. Be bonded to four different atoms or groups
2. Not be part of a double bond (sp² carbons cannot be chiral)
3. Not be in a symmetric environment where the mirror would be identical

Examples of groups that make a carbon chiral:
- Hydroxyl group (-OH)
- Methyl group (-CH₃) 
- Amino group (-NH₂)
- Carboxyl group (-COOH)
- Any different carbon chain or ring
    """,
    "enantiomers": """
Enantiomers are mirror image forms of a chiral molecule. They have identical physical properties (melting point, boiling point, solubility) except for:
- Interaction with plane-polarized light (opposite rotation)
- Interaction with other chiral substances
- Biological activity (often dramatically different)

The ratio of enantiomers in a mixture is described by enantiomeric excess (ee).
    """,
    "optical_activity": """
Chiral molecules rotate plane-polarized light. This property is called optical activity:
- One enantiomer rotates light to the right (dextrorotatory, +)
- The other enantiomer rotates light to the left (levorotatory, -)
- A racemic mixture (50:50) shows no net rotation

The specific rotation is measured using a polarimeter and is expressed in degrees.
    """,
    "chirality_in_drugs": """
Many important drugs are chiral. Examples:
- Ibuprofen: (S)-enantiomer is active as pain reliever
- Albuterol: (R)-enantiomer is a bronchodilator; (S)-actually increases bronchoconstriction
- Omeprazole: Requires racemization but (S)-form is more potent
- Thalidomide: (R)-sedative, (S)-teratogenic (causes birth defects!)
- Propranolol: (S)-enantiomer is active for beta-blockade

This is why single enantiomer drugs are preferred when possible.
    """,
    " CIP_RULES": """
The Cahn-Ingold-Prelog (CIP) priority rules assign R/S configuration:
1. Assign priorities to substituents based on atomic number (higher = priority 1)
2. If tie, look at next atom (continue until break)
3. Double bonds count as two identical atoms
4. With lowest priority pointing away:
   - Clockwise = R (Rectus)
   - Counterclockwise = S (Sinister)
    """,
    "biological_significance": """
Chirality is crucial in biological systems because:
- Enzymes are chiral (made of L-amino acids)
- Receptors have specific binding sites
- Only specific enantiomers fit properly

Thislock-and-key mechanism means:
- Mirror-image molecules cannot bind the same way
- Enantiomers can havecompletely different effects
- Natural neurotransmitters are chiral compounds
    """,
    "racemic_mixtures": """
Aracemic mixture contains equal amounts of two enantiomers. Historically, some drugs were marketed as racemates, but modern drug development often focuses on single enantiomers due to:
- Better efficacy profile
- Reduced side effects
- Clearer dose-response relationship
- Regulatory preference for single enantiomers
    """,
    "meso_compounds": """
Meso compounds have chiral centers but are achiral overall because they have:
- An internal plane of symmetry
- The two mirror images are identical

Example: Tartaric acid has meso form with two chiral centers but is achiral.
    """,
    "geometric_isomerism": """
Geometric isomerism (E/Z) is related to but different from chirality:
- E (Entgegen) = Trans configuration
- Z (Zusamman) = Cis configuration
- Different from R/S configuration

Not all geometric isomers are chiral, but both involve 3D spatial arrangement.
    """
}

CHIRAL_MOLECULES = {
    "lactic_acid": {
        "name": "Lactic Acid",
        "smiles": "CC(O)C(=O)O",
        "chiral_carbons": 1,
        "description": "Lactic acid has one chiral center (the central carbon). (S)-lactic acid is produced in muscles during exercise.",
        "enantiomers": {
            "(S)-lactic acid": "Produced in human muscles during exercise",
            "(R)-lactic acid": "Found in some bacteria and fermented foods"
        }
    },
    "glucose": {
        "name": "Glucose",
        "smiles": "C(C1C(C(C(C1O)O)O)O)O",
        "chiral_carbons": 4,
        "description": "D-Glucose has four chiral centers (C-2, C-3, C-4, C-5). Only D-glucose is metabolized by humans.",
        "enantiomers": {
            "D-Glucose": "The natural sugar used in metabolism",
            "L-Glucose": "Not metabolized by human enzymes"
        }
    },
    "alanine": {
        "name": "Alanine",
        "smiles": "CC(N)C(=O)O",
        "chiral_carbons": 1,
        "description": "Alanine is a chiral amino acid with one chiral center. L-alanine is the protein-forming form.",
        "enantiomers": {
            "L-Alanine": "Protein-building form found in nature",
            "D-Alanine": "Found in bacterial cell walls"
        }
    },
    "tartaric_acid": {
        "name": "Tartaric Acid",
        "smiles": "C(C(O)C(=O)O)C(O)C(=O)O",
        "chiral_carbons": 2,
        "description": "Tartaric acid has two chiral centers. The meso form has an internal plane of symmetry.",
        "enantiomers": {
            "(R,R)-tartaric acid": "Dextrorotatory form",
            "(S,S)-tartaric acid": "Levorotatory form",
            "Meso-tartaric acid": "Achiral internal symmetry"
        }
    },
    "ibuprofen": {
        "name": "Ibuprofen",
        "smiles": "CC(Cc1ccc(cc1)C(C)(C)C(=O)O)C",
        "chiral_carbons": 1,
        "description": "Ibuprofen has one chiral center. (S)-ibuprofen is the active form, but (R) converts in the body.",
        "enantiomers": {
            "(S)-ibuprofen": "Active pain-relieving form",
            "(R)-ibuprofen": "Inactive but converts to S-form"
        }
    },
    "thalidomide": {
        "name": "Thalidomide",
        "smiles": "O=C1C=C(N)C(=O)NC1=O",
        "chiral_carbons": 1,
        "description": "One enantiomer is a sedative, but the other causes severe birth defects. It interconverts in the body.",
        "enantiomers": {
            "(R)-thalidomide": "Sedative effect",
            "(S)-thalidomide": "Teratogenic (causes birth defects)"
        }
    },
    "amphetamine": {
        "name": "Amphetamine",
        "smiles": "CC(N)Cc1ccccc1",
        "chiral_carbons": 1,
        "description": "Amphetamine has one chiral center. (S)-enantiomer is more potent as a CNS stimulant.",
        "enantiomers": {
            "(S)-amphetamine": "More potent CNS stimulant",
            "(R)-amphetamine": "Less active enantiomer"
        }
    },
    "propranolol": {
        "name": "Propranolol",
        "smiles": "CC(C)NCC(O)COc1ccccc1",
        "chiral_carbons": 1,
        "description": "Propranolol has one chiral center. (S)-enantiomer is the active beta-blocker.",
        "enantiomers": {
            "(S)-propranolol": "Active beta-blocker",
            "(R)-propranolol": "Inactive for beta-blockade"
        }
    },
    "metoprolol": {
        "name": "Metoprolol",
        "smiles": "CC(C)NCC(O)COc1ccc(OC)cc1",
        "chiral_carbons": 1,
        "description": "Metoprolol is supplied as tartrate salt. (S)-enantiomer is the active form.",
        "enantiomers": {
            "(S)-metoprolol": "Active beta-blocker",
            "(R)-metoprolol": "Much less active"
        }
    },
    "atenolol": {
        "name": "Atenolol",
        "smiles": "CC(C)NCC(O)COc1ccc(NH2)cc1",
        "chiral_carbons": 1,
        "description": "Atenolol has one chiral center. Only (S)-atenolol is used clinically.",
        "enantiomers": {
            "(S)-atenolol": "Beta-1 selective blocker",
            "(R)-atenolol": "Inactive"
        }
    },
    "serotonin": {
        "name": "Serotonin",
        "smiles": "NCCc1c[nH]c2ccccc12O",
        "chiral_carbons": 0,
        "chiral_centers": "Tryptamine (no chiral carbons but nitrogen can be pseud chiral)",
        "description": "Serotonin has no chiral carbon centers but has a primary amine that can show basicity-related stereochemistry in binding."
    },
    "dopamine": {
        "name": "Dopamine",
        "smiles": "NCCc1ccc(O)cc1O",
        "chiral_carbons": 0,
        "description": "Dopamine is a catecholamine with no chiral centers but is essential neurotransmitter."
    },
    "epinephrine": {
        "name": "Epinephrine (Adrenaline)",
        "smiles": "CNCC(O)c1ccc(O)cc1O",
        "chiral_carbons": 1,
        "description": "Epinephrine has one chiral center at the benzylic carbon.",
        "enantiomers": {
            "(R)-epinephrine": "Natural active form",
            "(S)-epinephrine": "Synthetic, less active"
        }
    },
    "cortisol": {
        "name": "Cortisol",
        "smiles": "CC1CCC2C3C(C=CC2=1)C4CCC(C(C4)C(=O)CO)O",
        "chiral_carbons": 5,
        "description": "Cortisol has many chiral centers due to its steroid ring system. Essential steroid hormone."
    },
    "testosterone": {
        "name": "Testosterone",
        "smiles": "CC12CCC3C(C1CCC2O)CCC4=CC(=O)CCC34C",
        "chiral_carbons": 6,
        "description": "Testosterone has six chiral centers in the steroid nucleus."
    }
}

ELEMENT_CHIRALITY_NOTES = {
    "Carbon": "Carbon can form four bonds, making sp³ carbons potential chiral centers when bonded to four different groups. In organic molecules, look for carbons with four different substituents.",
    "Nitrogen": "Nitrogen can be chiral in some cases (trigonal pyramidal geometry with three different substituents), particularly in strained bicyclic systems. The lone pair creates the tetrahedral geometry.",
    "Sulfur": "Sulfur can be chiral when bonded to three different groups and has a lone pair (trigonal pyramidal). Sulfoxides (-S(=O)-) are often chiral.",
    "Phosphorus": "Phosphorus in phosphates can be chiral when esterified with different groups. Phosphoramidates and chiral phosphates exist.",
    "Chromium": "Transition metals can form chiral octahedral complexes when ligands differ. Chromium(III) complexes are often chiral.",
    "Cobalt": "Cobalt forms many chiral coordination complexes. Cobalt(III) complexes are typically octahedral with possible chirality.",
    "Iron": "Iron in hemoglobin creates a chiral environment. Iron-sulfur clusters in proteins can be chiral.",
    "Copper": "Copper complexes can be chiral. Many copper enzymes have chiral active sites.",
    "Nickel": "Nickel complexes can adopt chiral geometries. Some nickel enzymes have chiral active sites.",
    "Manganese": "Manganese in various oxidation states forms chiral complexes in enzymes like arginase.",
    "Arsenic": "Arsenic can form chiral compounds in pentavalent state with four different substituents.",
    "Tin": "Organotin compounds can be chiral when tin has four different groups.",
    "Gold": "Gold complexes can be chiral. Auranofin has a chiral gold center.",
    "Platinum": "Platinum complexes like cisplatin can show geometric but not chiral isomerism.",
    "Osmium": "Osmium complexes can be chiral with appropriate ligands."
}