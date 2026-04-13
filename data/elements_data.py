ELEMENTS_DATA = {
    "Hydrogen": {
        "symbol": "H", "atomic_number": 1, "atomic_mass": 1.008, "electron_config": "1s¹",
        "category": "Nonmetal", "period": 1, "group": 1,
        "theory": "Hydrogen is the lightest and most abundant element in the universe. It forms the basis of all organic chemistry as carbon typically bonds with hydrogen. In drugs, hydrogen is essential for forming molecular structures and is involved in hydrogen bonding interactions that affect drug-receptor binding.",
        "molecules": ["Water (H₂O)", "Methane (CH₄)", "Ammonia (NH₃)"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Helium": {
        "symbol": "He", "atomic_number": 2, "atomic_mass": 4.003, "electron_config": "1s²",
        "category": "Noble gas", "period": 1, "group": 18,
        "theory": "Helium is a noble gas used in medical imaging (MRI) and as a coolant for superconducting magnets. It is chemically inert and not typically found in drug molecules.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Lithium": {
        "symbol": "Li", "atomic_number": 3, "atomic_mass": 6.941, "electron_config": "[He] 2s¹",
        "category": "Alkali metal", "period": 2, "group": 1,
        "theory": "Lithium is used in psychiatry as a mood stabilizer for bipolar disorder. It affects neurotransmitter release and neuronal signaling. Lithium ions (Li⁺) compete with sodium and potassium ions in cellular processes.",
        "molecules": ["LiCl", "Li₂CO₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Lithium carbonate", "Lithium chloride"]
    },
    "Beryllium": {
        "symbol": "Be", "atomic_number": 4, "atomic_mass": 9.012, "electron_config": "[He] 2s²",
        "category": "Alkaline earth metal", "period": 2, "group": 2,
        "theory": "Beryllium is a toxic metal not found in biological systems. Its compounds are highly poisonous. In drugs, beryllium has no therapeutic use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Boron": {
        "symbol": "B", "atomic_number": 5, "atomic_mass": 10.81, "electron_config": "[He] 2s² 2p¹",
        "category": "Metalloid", "period": 2, "group": 13,
        "theory": "Boron is essential for plant growth but not typically found in drug molecules. Some boron compounds have shown anticancer and antiviral properties.",
        "molecules": ["Boric acid", "Borane"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Carbon": {
        "symbol": "C", "atomic_number": 6, "atomic_mass": 12.01, "electron_config": "[He] 2s² 2p²",
        "category": "Nonmetal", "period": 2, "group": 14,
        "theory": "Carbon is the basis of all organic chemistry and all known life. It can form four covalent bonds and creates the backbone of all drug molecules. Carbon atoms can be chiral centers when bonded to four different substituents, making them stereogenic centers. The tetrahedral geometry of sp³ carbons is crucial for molecular recognition in drug-receptor interactions.",
        "molecules": ["Methane (CH₄)", "Ethanol (C₂H₅OH)", "Benzene (C₆H₆)"],
        "chiral_center": True, "is_chiral": True,
        "drugsContaining": ["Aspirin", "Ibuprofen", "Glucose", "Cholesterol", "Caffeine"]
    },
    "Nitrogen": {
        "symbol": "N", "atomic_number": 7, "atomic_mass": 14.01, "electron_config": "[He] 2s² 2p³",
        "category": "Nonmetal", "period": 2, "group": 15,
        "theory": "Nitrogen is essential for life, found in amino acids, nucleic acids, and many drugs. It can form three covalent bonds. Nitrogen atoms can be chiral centers in some circumstances, particularly in ring systems. The lone pair on nitrogen makes it basic and able to accept protons, forming the basis of many amine drugs.",
        "molecules": ["Ammonia (NH₃)", "Nitric oxide (NO)", "Pyridine (C₅H₅N)"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Amphetamine", "Morphine", "Caffeine", "Penicillin"]
    },
    "Oxygen": {
        "symbol": "O", "atomic_number": 8, "atomic_mass": 16.00, "electron_config": "[He] 2s² 2p⁴",
        "category": "Nonmetal", "period": 2, "group": 16,
        "theory": "Oxygen is essential for life and forms the basis of many drug functional groups. It can form two covalent bonds. The electronegativity of oxygen creates polar bonds important for drug-water solubility and hydrogen bonding. Oxygen in alcohols and ethers is not chiral, but oxygen in ring systems like epoxy can be chiral.",
        "molecules": ["Water (H₂O)", "Oxygen gas (O₂)", "Carbon dioxide (CO₂)"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Aspirin", "Ibuprofen", "Estrogen", "Cortisol"]
    },
    "Fluorine": {
        "symbol": "F", "atomic_number": 9, "atomic_mass": 19.00, "electron_config": "[He] 2s² 2p⁵",
        "category": "Halogen", "period": 2, "group": 17,
        "theory": "Fluorine is the most electronegative element. Incorporating fluorine into drugs can increase their lipophilicity, metabolic stability, and binding affinity. Fluorinated drugs represent a significant class including anesthetics, antidepressants, and antibiotics.",
        "molecules": ["HF", "CF₄", "Fluorobenzene"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Fluoxetine", "Cortef", "5-Fluorouracil"]
    },
    "Neon": {
        "symbol": "Ne", "atomic_number": 10, "atomic_mass": 20.18, "electron_config": "[He] 2s² 2p⁶",
        "category": "Noble gas", "period": 2, "group": 18,
        "theory": "Neon is a noble gas that is chemically inert and not found in drug molecules.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Sodium": {
        "symbol": "Na", "atomic_number": 11, "atomic_mass": 22.99, "electron_config": "[Ne] 3s¹",
        "category": "Alkali metal", "period": 3, "group": 1,
        "theory": "Sodium ions are essential for nerve impulse transmission and cellular osmotic balance. Many drugs are formulated as sodium salts to improve solubility. Sodium bicarbonate is used to treat acidemia.",
        "molecules": ["NaCl", "NaOH", "NaHCO₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Sodium chloride", "Sodium bicarbonate", "Ampicillin sodium"]
    },
    "Magnesium": {
        "symbol": "Mg", "atomic_number": 12, "atomic_mass": 24.31, "electron_config": "[Ne] 3s²",
        "category": "Alkaline earth metal", "period": 3, "group": 2,
        "theory": "Magnesium is essential for over 300 enzymatic reactions in the body. It plays a crucial role in ATP binding and nucleic acid stability. Magnesium salts are used as laxatives and antacids.",
        "molecules": ["MgCl₂", "MgSO₄", "Mg(OH)₂"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Milk of magnesia", "Epsom salts"]
    },
    "Aluminum": {
        "symbol": "Al", "atomic_number": 13, "atomic_mass": 26.98, "electron_config": "[Ne] 3s² 3p¹",
        "category": "Post-transition metal", "period": 3, "group": 13,
        "theory": "Aluminum is the most abundant metal in Earth's crust. It is used in some antacid formulations and antiperspirants. Aluminum adjuvants are used in vaccines to enhance immune response.",
        "molecules": ["Al(OH)₃", "AlCl₃", "Al₂(SO₄)₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Aluminum hydroxide", "Alum vaccines"]
    },
    "Silicon": {
        "symbol": "Si", "atomic_number": 14, "atomic_mass": 28.09, "electron_config": "[Ne] 3s² 3p²",
        "category": "Metalloid", "period": 3, "group": 14,
        "theory": "Silicon is similar to carbon but forms less stable bonds. Silicone polymers are used in medical devices and breast implants. Some silicon-based drugs have been investigated.",
        "molecules": ["SiO₂", "SiCl₄", "Silane"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Phosphorus": {
        "symbol": "P", "atomic_number": 15, "atomic_mass": 30.97, "electron_config": "[Ne] 3s² 3p³",
        "category": "Nonmetal", "period": 3, "group": 15,
        "theory": "Phosphorus is essential for life, found in DNA, RNA, and ATP. Phosphate groups are involved in energy transfer. Phosphorus can form chiral centers when part of a phosphate ester with different substituents.",
        "molecules": ["Phosphoric acid", "ATP", "DNA"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Adenosine", "Ciprofloxacin", "Fosfomycin"]
    },
    "Sulfur": {
        "symbol": "S", "atomic_number": 16, "atomic_mass": 32.07, "electron_config": "[Ne] 3s² 3p⁴",
        "category": "Nonmetal", "period": 3, "group": 16,
        "theory": "Sulfur is found in amino acids (cysteine, methionine) and many drugs. It can form disulfide bonds important for protein structure. Sulfur is chiral when bonded to four different groups due to its lone pair creating stereochemistry.",
        "molecules": ["H₂S", "SO₂", "Dimethyl sulfide"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Penicillin", "Cystine", "Methionine"]
    },
    "Chlorine": {
        "symbol": "Cl", "atomic_number": 17, "atomic_mass": 35.45, "electron_config": "[Ne] 3s² 3p⁵",
        "category": "Halogen", "period": 3, "group": 17,
        "theory": "Chlorine is essential for maintaining electrolyte balance. Chloride ions are the most abundant anions in the body. Chlorinated compounds are common in disinfectants and some drugs. Chlorine atoms are not chiral.",
        "molecules": ["HCl", "NaCl", "Cl₂"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Chloroquine", "Chlorpheniramine", "Chlordiazepoxide"]
    },
    "Argon": {
        "symbol": "Ar", "atomic_number": 18, "atomic_mass": 39.95, "electron_config": "[Ne] 3s² 3p⁶",
        "category": "Noble gas", "period": 3, "group": 18,
        "theory": "Argon is a noble gas not involved in biological processes or drug molecules.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Potassium": {
        "symbol": "K", "atomic_number": 19, "atomic_mass": 39.10, "electron_config": "[Ar] 4s¹",
        "category": "Alkali metal", "period": 4, "group": 1,
        "theory": "Potassium is essential for nerve function and muscle contraction. Many drugs use potassium salts. Potassium ions are vital for cellular function.",
        "molecules": ["KCl", "KOH", "KNO₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Potassium chloride", "Potassium iodide"]
    },
    "Calcium": {
        "symbol": "Ca", "atomic_number": 20, "atomic_mass": 40.08, "electron_config": "[Ar] 4s²",
        "category": "Alkaline earth metal", "period": 4, "group": 2,
        "theory": "Calcium is essential for bone structure, muscle contraction, and neural signaling. Calcium salts are widely used in supplements and antacids.",
        "molecules": ["CaCO₃", "CaCl₂", "Ca(OH)₂"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Calcium carbonate", "Calcium gluconate", "Calcium channel blockers"]
    },
    "Scandium": {
        "symbol": "Sc", "atomic_number": 21, "atomic_mass": 44.96, "electron_config": "[Ar] 3d¹ 4s²",
        "category": "Transition metal", "period": 4, "group": 3,
        "theory": "Scandium has no known biological role and limited use in drugs.",
        "molecules": ["Sc₂O₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Titanium": {
        "symbol": "Ti", "atomic_number": 22, "atomic_mass": 47.87, "electron_config": "[Ar] 3d² 4s²",
        "category": "Transition metal", "period": 4, "group": 4,
        "theory": "Titanium is biocompatible and used in medical implants and prosthetics. Titanium dioxide is used in sunscreens.",
        "molecules": ["TiO₂", "TiCl₄"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Titanium dioxide sunscreen"]
    },
    "Vanadium": {
        "symbol": "V", "atomic_number": 23, "atomic_mass": 50.94, "electron_config": "[Ar] 3d³ 4s²",
        "category": "Transition metal", "period": 4, "group": 5,
        "theory": "Vanadium shows insulin-like effects and is being studied for diabetes treatment. Some vanadium compounds have anticancer properties.",
        "molecules": ["VO₂⁺", "V₂O₅"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Chromium": {
        "symbol": "Cr", "atomic_number": 24, "atomic_mass": 52.00, "electron_config": "[Ar] 3d⁵ 4s¹",
        "category": "Transition metal", "period": 4, "group": 6,
        "theory": "Chromium is essential for glucose metabolism. Chromium supplements are marketed for diabetes and weight loss. Chromium in oxidation state +3 can form chiral complexes.",
        "molecules": ["Cr³⁺", "Cr₂O₇²⁻", "CrCl₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Chromium supplements"]
    },
    "Manganese": {
        "symbol": "Mn", "atomic_number": 25, "atomic_mass": 54.94, "electron_config": "[Ar] 3d⁵ 4s²",
        "category": "Transition metal", "period": 4, "group": 7,
        "theory": "Manganese is essential for superoxide dismutase and bone formation. It forms chiral complexes in various oxidation states.",
        "molecules": ["Mn²⁺", "MnO₂", "MnSOD"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Iron": {
        "symbol": "Fe", "atomic_number": 26, "atomic_mass": 55.85, "electron_config": "[Ar] 3d⁶ 4s²",
        "category": "Transition metal", "period": 4, "group": 8,
        "theory": "Iron is essential for oxygen transport (hemoglobin) and cellular respiration. Iron deficiency is the most common nutritional deficiency. Iron forms chiral complexes in many enzymes.",
        "molecules": ["Fe²⁺", "Fe³⁺", "Heme"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Iron supplements", "Ferrous sulfate"]
    },
    "Cobalt": {
        "symbol": "Co", "atomic_number": 27, "atomic_mass": 58.93, "electron_config": "[Ar] 3d⁷ 4s²",
        "category": "Transition metal", "period": 4, "group": 9,
        "theory": "Cobalt is essential for vitamin B12, which is required for DNA synthesis. Cobalt-60 is used in cancer radiation therapy. Cobalt forms chiral complexes.",
        "molecules": ["Co²⁺", "Co³⁺", "Vitamin B12"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Vitamin B12", "Cobalt-60 therapy"]
    },
    "Nickel": {
        "symbol": "Ni", "atomic_number": 28, "atomic_mass": 58.69, "electron_config": "[Ar] 3d⁸ 4s²",
        "category": "Transition metal", "period": 4, "group": 10,
        "theory": "Nickel is essential for some enzymes (urease). Some nickel compounds are carcinogenic. Nickel allergies are common. Nickel can form chiral complexes.",
        "molecules": ["Ni²⁺", "NiO", "Nickel carbonyl"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Copper": {
        "symbol": "Cu", "atomic_number": 29, "atomic_mass": 63.55, "electron_config": "[Ar] 3d¹⁰ 4s¹",
        "category": "Transition metal", "period": 4, "group": 11,
        "theory": "Copper is essential for electron transport and antioxidant defense. Wilson's disease involves copper accumulation. Copper forms chiral complexes in many enzymes.",
        "molecules": ["Cu²⁺", "Cu⁺", "Ceruloplasmin"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Copper supplements"]
    },
    "Zinc": {
        "symbol": "Zn", "atomic_number": 30, "atomic_mass": 65.38, "electron_config": "[Ar] 3d¹⁰ 4s²",
        "category": "Transition metal", "period": 4, "group": 12,
        "theory": "Zinc is essential for over 300 enzymatic reactions and immune function. Zinc is used in topical ointments and supplements. Zinc ions are not chiral.",
        "molecules": ["Zn²⁺", "ZnO", "Zinc sulfide"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Zinc oxide", "Zinc supplements", "Zinc gluconate"]
    },
    "Gallium": {
        "symbol": "Ga", "atomic_number": 31, "atomic_mass": 69.72, "electron_config": "[Ar] 3d¹⁰ 4s² 4p¹",
        "category": "Post-transition metal", "period": 4, "group": 13,
        "theory": "Gallium is used in cancer imaging and treatment. Gallium nitrate is used to treat hypercalcemia of malignancy.",
        "molecules": ["Ga³⁺", "Ga(NO₃)₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Gallium nitrate"]
    },
    "Germanium": {
        "symbol": "Ge", "atomic_number": 32, "atomic_mass": 72.63, "electron_config": "[Ar] 3d¹⁰ 4s² 4p²",
        "category": "Metalloid", "period": 4, "group": 14,
        "theory": "Germanium has been studied for anticancer and antiviral properties. Some germanium compounds have been explored as potential drugs.",
        "molecules": ["GeO₂", "GeCl₄"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Arsenic": {
        "symbol": "As", "atomic_number": 33, "atomic_mass": 74.92, "electron_config": "[Ar] 3d¹⁰ 4s² 4p³",
        "category": "Metalloid", "period": 4, "group": 15,
        "theory": "Arsenic is toxic but some arsenic compounds are used in cancer treatment (arsenic trioxide for leukemia). Arsenic can form chiral compounds.",
        "molecules": ["As₂O₃", "AsH₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Arsenic trioxide"]
    },
    "Selenium": {
        "symbol": "Se", "atomic_number": 34, "atomic_mass": 78.97, "electron_config": "[Ar] 3d¹⁰ 4s² 4p⁴",
        "category": "Nonmetal", "period": 4, "group": 16,
        "theory": "Selenium is essential in small amounts as part of selenoproteins and抗氧化 enzymes. Selenium deficiency is linked to several diseases. Selenium can be chiral.",
        "molecules": ["Se", "H₂Se", "Selenocysteine"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Selenium supplements"]
    },
    "Bromine": {
        "symbol": "Br", "atomic_number": 35, "atomic_mass": 79.90, "electron_config": "[Ar] 3d¹⁰ 4s² 4p⁵",
        "category": "Halogen", "period": 4, "group": 17,
        "theory": "Bromine is less common than chlorine in biology. Brominated compounds have sedative and anticonvulsant properties. Bromine atoms are not chiral.",
        "molecules": ["HBr", "NaBr", "Br₂"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Bromides", "Bromazepam"]
    },
    "Krypton": {
        "symbol": "Kr", "atomic_number": 36, "atomic_mass": 83.80, "electron_config": "[Ar] 3d¹⁰ 4s² 4p⁶",
        "category": "Noble gas", "period": 4, "group": 18,
        "theory": "Krypton is a noble gas with no biological role. Krypton-85 is used in medical imaging.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Rubidium": {
        "symbol": "Rb", "atomic_number": 37, "atomic_mass": 85.47, "electron_config": "[Kr] 5s¹",
        "category": "Alkali metal", "period": 5, "group": 1,
        "theory": "Rubidium is similar to potassium and can substitute for it in some biological processes. It is being studied for depression treatment.",
        "molecules": ["RbCl"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Strontium": {
        "symbol": "Sr", "atomic_number": 38, "atomic_mass": 87.62, "electron_config": "[Kr] 5s²",
        "category": "Alkaline earth metal", "period": 5, "group": 2,
        "theory": "Strontium is similar to calcium and can incorporate into bone. Strontium ranelate is used to treat osteoporosis.",
        "molecules": ["SrCO₃", "SrCl₂"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Strontium ranelate"]
    },
    "Yttrium": {
        "symbol": "Y", "atomic_number": 39, "atomic_mass": 88.91, "electron_config": "[Kr] 4d¹ 5s²",
        "category": "Transition metal", "period": 5, "group": 3,
        "theory": "Yttrium-90 is used in radioimmunotherapy for cancer. Yttrium can form chiral complexes.",
        "molecules": ["Y₂O₃", "YCl₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Yttrium-90 therapy"]
    },
    "Zirconium": {
        "symbol": "Zr", "atomic_number": 40, "atomic_mass": 91.22, "electron_config": "[Kr] 4d² 5s²",
        "category": "Transition metal", "period": 5, "group": 4,
        "theory": "Zirconium is used in medical implants due to its biocompatibility. Zirconium dioxide is used in some dental applications.",
        "molecules": ["ZrO₂", "ZrCl₄"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Niobium": {
        "symbol": "Nb", "atomic_number": 41, "atomic_mass": 92.91, "electron_config": "[Kr] 4d⁴ 5s¹",
        "category": "Transition metal", "period": 5, "group": 5,
        "theory": "Niobium is used in some medical implants and superconducting materials.",
        "molecules": ["Nb₂O₅"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Molybdenum": {
        "symbol": "Mo", "atomic_number": 42, "atomic_mass": 95.95, "electron_config": "[Kr] 4d⁵ 5s¹",
        "category": "Transition metal", "period": 5, "group": 6,
        "theory": "Molybdenum is essential for several enzymes (xanthine oxidase, sulfite oxidase). Molybdenum deficiency is rare.",
        "molecules": ["MoO₄²⁻", "Molybdopterin"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Technetium": {
        "symbol": "Tc", "atomic_number": 43, "atomic_mass": 98.00, "electron_config": "[Kr] 4d⁵ 5s²",
        "category": "Transition metal", "period": 5, "group": 7,
        "theory": "Technetium-99m is the most widely used radioisotope in nuclear medicine imaging. VariousTc compounds target different organs.",
        "molecules": ["Tc-99m complexes"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Technetium-99m scans"]
    },
    "Ruthenium": {
        "symbol": "Ru", "atomic_number": 44, "atomic_mass": 101.07, "electron_config": "[Kr] 4d⁷ 5s¹",
        "category": "Transition metal", "period": 5, "group": 8,
        "theory": "Ruthenium compounds show anticancer activity. Some ruthenium complexes are being developed as potential anticancer drugs.",
        "molecules": ["Ru²⁺", "Ru³⁺"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Rhodium": {
        "symbol": "Rh", "atomic_number": 45, "atomic_mass": 102.91, "electron_config": "[Kr] 4d⁸ 5s¹",
        "category": "Transition metal", "period": 5, "group": 9,
        "theory": "Rhodium is rare and expensive. It forms chiral complexes and has limited medical applications.",
        "molecules": ["RhCl₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Palladium": {
        "symbol": "Pd", "atomic_number": 46, "atomic_mass": 106.42, "electron_config": "[Kr] 4d¹⁰",
        "category": "Transition metal", "period": 5, "group": 10,
        "theory": "Palladium is used in catalytic converters and some medical devices. Palladium compounds are being studied for anticancer activity.",
        "molecules": ["PdCl₂"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Silver": {
        "symbol": "Ag", "atomic_number": 47, "atomic_mass": 107.87, "electron_config": "[Kr] 4d¹⁰ 5s¹",
        "category": "Transition metal", "period": 5, "group": 11,
        "theory": "Silver has antimicrobial properties. Silver sulfadiazine is used to prevent infections in burns. Silver forms chiral complexes.",
        "molecules": ["Ag⁺", "AgNO₃", "Ag₂S"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Silver sulfadiazine"]
    },
    "Cadmium": {
        "symbol": "Cd", "atomic_number": 48, "atomic_mass": 112.41, "electron_config": "[Kr] 4d¹⁰ 5s²",
        "category": "Transition metal", "period": 5, "group": 12,
        "theory": "Cadmium is toxic and accumulates in the body. It has no therapeutic use but is found in some industrial exposures.",
        "molecules": ["Cd²⁺", "CdS"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Indium": {
        "symbol": "In", "atomic_number": 49, "atomic_mass": 114.82, "electron_config": "[Kr] 4d¹⁰ 5s² 5p¹",
        "category": "Post-transition metal", "period": 5, "group": 13,
        "theory": "Indium-111 is used in nuclear medicine imaging. Indium compounds are used in some diagnostic applications.",
        "molecules": ["In³⁺", "InCl₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Indium-111 scan"]
    },
    "Tin": {
        "symbol": "Sn", "atomic_number": 50, "atomic_mass": 118.71, "electron_config": "[Kr] 4d¹⁰ 5s² 5p²",
        "category": "Post-transition metal", "period": 5, "group": 14,
        "theory": "Organotin compounds are toxic. Some tin compounds have been investigated for anticancer activity. Tin can form chiral compounds.",
        "molecules": ["SnO₂", "SnCl₂", "SnCl₄"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Antimony": {
        "symbol": "Sb", "atomic_number": 51, "atomic_mass": 121.76, "electron_config": "[Kr] 4d¹⁰ 5s² 5p³",
        "category": "Metalloid", "period": 5, "group": 15,
        "theory": "Antimony compounds are used to treat parasitic infections (leishmaniasis, schistosomiasis). Antimony can form chiral compounds.",
        "molecules": ["Sb₂O₃", "SbCl₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Antimony compounds"]
    },
    "Tellurium": {
        "symbol": "Te", "atomic_number": 52, "atomic_mass": 127.60, "electron_config": "[Kr] 4d¹⁰ 5s² 5p⁴",
        "category": "Metalloid", "period": 5, "group": 16,
        "theory": "Tellurium is toxic but some compounds have been studied for anticancer activity. Tellurium can form chiral compounds.",
        "molecules": ["TeO₂", "TeCl₄"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Iodine": {
        "symbol": "I", "atomic_number": 53, "atomic_mass": 126.90, "electron_config": "[Kr] 4d¹⁰ 5s² 5p⁵",
        "category": "Halogen", "period": 5, "group": 17,
        "theory": "Iodine is essential for thyroid hormone synthesis. Iodine-131 is used to treat thyroid cancer and hyperthyroidism. Iodine is used as a disinfectant.",
        "molecules": ["I₂", "KI", "NaI"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Iodine-131", "Povidone-iodine", "KI supplements"]
    },
    "Xenon": {
        "symbol": "Xe", "atomic_number": 54, "atomic_mass": 131.29, "electron_config": "[Kr] 4d¹⁰ 5s² 5p⁶",
        "category": "Noble gas", "period": 5, "group": 18,
        "theory": "Xenon is used as an anesthetic gas. It is the only noble gas with significant anesthetic properties. Xenon is also used in imaging.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Xenon anesthetic"]
    },
    "Cesium": {
        "symbol": "Cs", "atomic_number": 55, "atomic_mass": 132.91, "electron_config": "[Xe] 6s¹",
        "category": "Alkali metal", "period": 6, "group": 1,
        "theory": "Cesium is similar to potassium. Cesium-137 is used in radiation therapy. Cesium chloride has been studied as an alternative cancer treatment.",
        "molecules": ["CsCl", "Cs-137"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Barium": {
        "symbol": "Ba", "atomic_number": 56, "atomic_mass": 137.33, "electron_config": "[Xe] 6s²",
        "category": "Alkaline earth metal", "period": 6, "group": 2,
        "theory": "Barium sulfate is used as a contrast agent in X-ray imaging of the gastrointestinal tract. Barium is toxic if absorbed.",
        "molecules": ["BaSO₄", "BaCl₂"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Barium sulfate"]
    },
    "Lanthanum": {
        "symbol": "La", "atomic_number": 57, "atomic_mass": 138.91, "electron_config": "[Xe] 5d¹ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Lanthanides are used in some medical imaging and cancer treatment. Lanthanum carbonate is used to treat hyperphosphatemia.",
        "molecules": ["La₂O₃", "LaCl₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Lanthanum carbonate"]
    },
    "Cerium": {
        "symbol": "Ce", "atomic_number": 58, "atomic_mass": 140.12, "electron_config": "[Xe] 4f¹ 5d¹ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Cerium is the most abundant rare earth. Cerium oxide is used in some topical formulations for wound healing.",
        "molecules": ["CeO₂", "CeCl₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Praseodymium": {
        "symbol": "Pr", "atomic_number": 59, "atomic_mass": 140.91, "electron_config": "[Xe] 4f³ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Praseodymium is used in some magnetic applications. Limited medical use.",
        "molecules": ["Pr₂O₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Neodymium": {
        "symbol": "Nd", "atomic_number": 60, "atomic_mass": 144.24, "electron_config": "[Xe] 4f⁴ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Neodymium is used in magnets. Nd:YAG lasers are used in surgery. Neodymium can form chiral complexes.",
        "molecules": ["Nd₂O₃", "NdCl₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Nd:YAG lasers"]
    },
    "Promethium": {
        "symbol": "Pm", "atomic_number": 61, "atomic_mass": 145.00, "electron_config": "[Xe] 4f⁵ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Promethium is radioactive and has no natural occurrence. Pm-147 has been used in nuclear batteries for medical devices.",
        "molecules": ["Pm-147"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Samarium": {
        "symbol": "Sm", "atomic_number": 62, "atomic_mass": 150.36, "electron_config": "[Xe] 4f⁶ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Samarium-153 is used to treat bone pain from cancer metastases. Sm-153 EDTMP targets bone.",
        "molecules": ["Sm-153", "SmCl₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Samarium-153 EDTMP"]
    },
    "Europium": {
        "symbol": "Eu", "atomic_number": 63, "atomic_mass": 151.96, "electron_config": "[Xe] 4f⁷ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Europium is used in some medical imaging and as a dopant in luminescent materials. Eu can form chiral complexes.",
        "molecules": ["Eu³⁺", "EuCl₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Gadolinium": {
        "symbol": "Gd", "atomic_number": 64, "atomic_mass": 157.25, "electron_config": "[Xe] 4f⁷ 5d¹ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Gadolinium compounds are used as contrast agents in MRI. Gd³⁺ is highly paramagnetic. Gd-DTPA is a common contrast agent.",
        "molecules": ["Gd-DTPA", "GdCl₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Gadolinium contrast agents"]
    },
    "Terbium": {
        "symbol": "Tb", "atomic_number": 65, "atomic_mass": 158.93, "electron_config": "[Xe] 4f⁹ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Terbium is used in some medical imaging applications. It can form chiral complexes.",
        "molecules": ["TbCl₃", "Tb₂O₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Dysprosium": {
        "symbol": "Dy", "atomic_number": 66, "atomic_mass": 162.50, "electron_config": "[Xe] 4f¹⁰ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Dysprosium is used in some medical applications and as a neutron absorber. Dy can form chiral complexes.",
        "molecules": ["DyCl₃", "Dy₂O₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Holmium": {
        "symbol": "Ho", "atomic_number": 67, "atomic_mass": 164.93, "electron_config": "[Xe] 4f¹¹ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Holmium lasers are used in surgery (holmium:YAG). Ho-166 is used in cancer treatment.",
        "molecules": ["Ho:YAG", "Ho-166"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Holmium lasers"]
    },
    "Erbium": {
        "symbol": "Er", "atomic_number": 68, "atomic_mass": 167.26, "electron_config": "[Xe] 4f¹² 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Erbium lasers are used in dermatology and dentistry. Er:YAG lasers are used for skin resurfacing.",
        "molecules": ["Er:YAG", "ErCl₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Erbium lasers"]
    },
    "Thulium": {
        "symbol": "Tm", "atomic_number": 69, "atomic_mass": 168.93, "electron_config": "[Xe] 4f¹³ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Thulium is the least abundant lanthanide. Tm-170 is used in portable X-ray devices.",
        "molecules": ["Tm-170", "TmCl₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Ytterbium": {
        "symbol": "Yb", "atomic_number": 70, "atomic_mass": 173.05, "electron_config": "[Xe] 4f¹⁴ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Ytterbium is used in some medical imaging. Yb can form chiral complexes.",
        "molecules": ["YbCl₃", "Yb₂O₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Lutetium": {
        "symbol": "Lu", "atomic_number": 71, "atomic_mass": 174.97, "electron_config": "[Xe] 4f¹⁴ 5d¹ 6s²",
        "category": "Lanthanide", "period": 6, "group": 3,
        "theory": "Lutetium-177 is used in cancer therapy (radiopharmaceuticals). Lu-177 DOTATATE is used for neuroendocrine tumors.",
        "molecules": ["Lu-177", "LuCl₃"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Lu-177 DOTATATE"]
    },
    "Hafnium": {
        "symbol": "Hf", "atomic_number": 72, "atomic_mass": 178.49, "electron_config": "[Xe] 4f¹⁴ 5d² 6s²",
        "category": "Transition metal", "period": 6, "group": 4,
        "theory": "Hafnium is similar to zirconium and is used in some medical implants. Hf-178 is being studied for cancer treatment.",
        "molecules": ["HfO₂", "HfCl₄"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Tantalum": {
        "symbol": "Ta", "atomic_number": 73, "atomic_mass": 180.95, "electron_config": "[Xe] 4f¹⁴ 5d³ 6s²",
        "category": "Transition metal", "period": 6, "group": 5,
        "theory": "Tantalum is highly biocompatible and used in medical implants and prosthetics.",
        "molecules": ["Ta₂O₅", "TaC"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Tantalum implants"]
    },
    "Tungsten": {
        "symbol": "W", "atomic_number": 74, "atomic_mass": 183.84, "electron_config": "[Xe] 4f¹⁴ 5d⁴ 6s²",
        "category": "Transition metal", "period": 6, "group": 6,
        "theory": "Tungsten is used in surgical instruments and some medical devices. Tungsten compounds can be toxic.",
        "molecules": ["WC", "W₂C"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Rhenium": {
        "symbol": "Re", "atomic_number": 75, "atomic_mass": 186.21, "electron_config": "[Xe] 4f¹⁴ 5d⁵ 6s²",
        "category": "Transition metal", "period": 6, "group": 7,
        "theory": "Rhenium-186 and Re-188 are used in cancer therapy. Re-186 HEDP is used for bone metastases.",
        "molecules": ["Re-186", "Re-188"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Rhenium-186 HEDP"]
    },
    "Osmium": {
        "symbol": "Os", "atomic_number": 76, "atomic_mass": 190.23, "electron_config": "[Xe] 4f¹⁴ 5d⁶ 6s²",
        "category": "Transition metal", "period": 6, "group": 8,
        "theory": "Osmium is the densest element. Some osmium compounds have been studied for anticancer activity. Os can form chiral complexes.",
        "molecules": ["OsO₄", "OsCl₄"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Iridium": {
        "symbol": "Ir", "atomic_number": 77, "atomic_mass": 192.22, "electron_config": "[Xe] 4f¹⁴ 5d⁷ 6s²",
        "category": "Transition metal", "period": 6, "group": 9,
        "theory": "Iridium is highly inert and used in some medical devices. Ir-192 is used in cancer brachytherapy. Ir can form chiral complexes.",
        "molecules": ["Ir-192", "IrCl₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Iridium-192 therapy"]
    },
    "Platinum": {
        "symbol": "Pt", "atomic_number": 78, "atomic_mass": 195.08, "electron_config": "[Xe] 4f¹⁴ 5d⁹ 6s¹",
        "category": "Transition metal", "period": 6, "group": 10,
        "theory": "Platinum is the basis of important anticancer drugs (cisplatin, carboplatin, oxaliplatin). Pt complexes form covalent bonds with DNA. Pt can exist as chiral complexes.",
        "molecules": ["Cisplatin", "Carboplatin", "Oxaliplatin"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Cisplatin", "Carboplatin", "Oxaliplatin", "Nedaplatin"]
    },
    "Gold": {
        "symbol": "Au", "atomic_number": 79, "atomic_mass": 196.97, "electron_config": "[Xe] 4f¹⁴ 5d¹⁰ 6s¹",
        "category": "Transition metal", "period": 6, "group": 11,
        "theory": "Gold has been used in medicine for centuries (Rheumatoid arthritis). Auranofin is used for rheumatoid arthritis. Gold nanoparticles are used in diagnostics and drug delivery. Au can form chiral complexes.",
        "molecules": ["Auranofin", "Au⁺", "Au³⁺"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Auranofin", "Gold sodium thiomalate"]
    },
    "Mercury": {
        "symbol": "Hg", "atomic_number": 80, "atomic_mass": 200.59, "electron_config": "[Xe] 4f¹⁴ 5d¹⁰ 6s²",
        "category": "Transition metal", "period": 6, "group": 12,
        "theory": "Mercury is toxic. Historically used in medications (mercurial diuretics). Now banned due to toxicity. Mercury can form chiral compounds.",
        "molecules": ["HgCl₂", "Hg₂Cl₂"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Thallium": {
        "symbol": "Tl", "atomic_number": 81, "atomic_mass": 204.38, "electron_config": "[Xe] 4f¹⁴ 5d¹⁰ 6s² 6p¹",
        "category": "Post-transition metal", "period": 6, "group": 13,
        "theory": "Thallium is highly toxic. Thallium-201 is used in nuclear medicine cardiac imaging. Tl can form chiral compounds.",
        "molecules": ["Tl-201", "Tl₂SO₄"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Thallium-201 scan"]
    },
    "Lead": {
        "symbol": "Pb", "atomic_number": 82, "atomic_mass": 207.20, "electron_config": "[Xe] 4f¹⁴ 5d¹⁰ 6s² 6p²",
        "category": "Post-transition metal", "period": 6, "group": 14,
        "theory": "Lead is toxic. Lead compounds have no therapeutic use. Lead poisoning is a significant health concern. Pb can form chiral compounds.",
        "molecules": ["PbCl₂", "Pb(NO₃)₂"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": []
    },
    "Bismuth": {
        "symbol": "Bi", "atomic_number": 83, "atomic_mass": 208.98, "electron_config": "[Xe] 4f¹⁴ 5d¹⁰ 6s² 6p³",
        "category": "Post-transition metal", "period": 6, "group": 15,
        "theory": "Bismuth is used in medications for gastrointestinal disorders (Pepto-Bismol). Bi compounds have low toxicity. Bismuth can form chiral compounds.",
        "molecules": ["Bismuth subsalicylate", "BiCl₃"],
        "chiral_center": True, "is_chiral": True,
        "drugs_containing": ["Bismuth subsalicylate", "Bismuth subcitrate"]
    },
    "Polonium": {
        "symbol": "Po", "atomic_number": 84, "atomic_mass": 209.00, "electron_config": "[Xe] 4f¹⁴ 5d¹⁰ 6s² 6p⁴",
        "category": "Metalloid", "period": 6, "group": 16,
        "theory": "Polonium is highly radioactive and toxic. Po-210 was used in some cancer treatment. Po has no current therapeutic use.",
        "molecules": ["Po-210"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Astatine": {
        "symbol": "At", "atomic_number": 85, "atomic_mass": 210.00, "electron_config": "[Xe] 4f¹⁴ 5d¹⁰ 6s² 6p⁵",
        "category": "Halogen", "period": 6, "group": 17,
        "theory": "Astatine is the rarest naturally occurring element. At-211 is being studied for targeted cancer radiotherapy.",
        "molecules": ["At-211"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["At-211 targeted therapy"]
    },
    "Radon": {
        "symbol": "Rn", "atomic_number": 86, "atomic_mass": 222.00, "electron_config": "[Xe] 4f¹⁴ 5d¹⁰ 6s² 6p⁶",
        "category": "Noble gas", "period": 6, "group": 18,
        "theory": "Radon is radioactive and a health hazard. Rn-222 is used in some cancer treatment. Rn has no therapeutic drugs.",
        "molecules": ["Rn-222"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Francium": {
        "symbol": "Fr", "atomic_number": 87, "atomic_mass": 223.00, "electron_config": "[Rn] 7s¹",
        "category": "Alkali metal", "period": 7, "group": 1,
        "theory": "Francium is extremely rare and radioactive. No therapeutic use.",
        "molecules": ["Fr-223"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Radium": {
        "symbol": "Ra", "atomic_number": 88, "atomic_mass": 226.00, "electron_config": "[Rn] 7s²",
        "category": "Alkaline earth metal", "period": 7, "group": 2,
        "theory": "Radium was historically used to treat cancer (Radon generator). Ra-223 is used to treat bone metastases from prostate cancer.",
        "molecules": ["Ra-223", "RaCl₂"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Radium-223 dichloride"]
    },
    "Actinium": {
        "symbol": "Ac", "atomic_number": 89, "atomic_mass": 227.00, "electron_config": "[Rn] 6d¹ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Actinium is radioactive. Ac-225 is being studied for targeted alpha therapy for cancer.",
        "molecules": ["Ac-225"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Ac-225 targeted therapy"]
    },
    "Thorium": {
        "symbol": "Th", "atomic_number": 90, "atomic_mass": 232.04, "electron_config": "[Rn] 6d² 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Thorium is radioactive. Th-230 is being studied for cancer treatment. Limited medical use.",
        "molecules": ["Th-230", "ThO₂"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Protactinium": {
        "symbol": "Pa", "atomic_number": 91, "atomic_mass": 231.04, "electron_config": "[Rn] 5f² 6d¹ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Protactinium is radioactive and rare. No therapeutic use.",
        "molecules": ["Pa-231"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Uranium": {
        "symbol": "U", "atomic_number": 92, "atomic_mass": 238.03, "electron_config": "[Rn] 5f³ 6d¹ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Uranium is radioactive and toxic. No therapeutic use. Depleted uranium is used in some medical devices.",
        "molecules": ["UO₂", "UF₆"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Neptunium": {
        "symbol": "Np", "atomic_number": 93, "atomic_mass": 237.00, "electron_config": "[Rn] 5f⁴ 6d¹ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Neptunium is synthetic and radioactive. Np-237 is used in neutron detection. No therapeutic use.",
        "molecules": ["Np-237"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Plutonium": {
        "symbol": "Pu", "atomic_number": 94, "atomic_mass": 244.00, "electron_config": "[Rn] 5f⁶ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Plutonium is highly radioactive and toxic. No therapeutic use. Pu-238 is used in spacecraft power.",
        "molecules": ["Pu-238", "PuO₂"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Americium": {
        "symbol": "Am", "atomic_number": 95, "atomic_mass": 243.00, "electron_config": "[Rn] 5f⁷ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Americium is synthetic. Am-241 is used in smoke detectors. No therapeutic use.",
        "molecules": ["Am-241"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Curium": {
        "symbol": "Cm", "atomic_number": 96, "atomic_mass": 247.00, "electron_config": "[Rn] 5f⁷ 6d¹ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Curium is named after Marie Curie. Cm-244 is used as power source in spacecraft.",
        "molecules": ["Cm-244"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Berkelium": {
        "symbol": "Bk", "atomic_number": 97, "atomic_mass": 247.00, "electron_config": "[Rn] 5f⁹ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Berkelium is synthetic and rare. No therapeutic use.",
        "molecules": ["Bk-247"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Californium": {
        "symbol": "Cf", "atomic_number": 98, "atomic_mass": 251.00, "electron_config": "[Rn] 5f¹⁰ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Californium is used in cancer treatment (neutron capture therapy). Cf-252 is used as neutron source.",
        "molecules": ["Cf-252"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": ["Californium-252 therapy"]
    },
    "Einsteinium": {
        "symbol": "Es", "atomic_number": 99, "atomic_mass": 252.00, "electron_config": "[Rn] 5f¹¹ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Einsteinium was discovered in hydrogen bomb debris. Too rare for medical use.",
        "molecules": ["Es-252"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Fermium": {
        "symbol": "Fm", "atomic_number": 100, "atomic_mass": 257.00, "electron_config": "[Rn] 5f¹² 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Fermium is synthetic and exists only in traces. No therapeutic use.",
        "molecules": ["Fm-257"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Mendelevium": {
        "symbol": "Md", "atomic_number": 101, "atomic_mass": 258.00, "electron_config": "[Rn] 5f¹³ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Mendelevium is named after Dmitri Mendeleev. No therapeutic use.",
        "molecules": ["Md-258"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Nobelium": {
        "symbol": "No", "atomic_number": 102, "atomic_mass": 259.00, "electron_config": "[Rn] 5f¹⁴ 7s²",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Nobelium is named after Alfred Nobel. No therapeutic use.",
        "molecules": ["No-259"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Lawrencium": {
        "symbol": "Lr", "atomic_number": 103, "atomic_mass": 262.00, "electron_config": "[Rn] 5f¹⁴ 7s² 7p¹",
        "category": "Actinide", "period": 7, "group": 3,
        "theory": "Lawrencium is named after Ernest Lawrence. No therapeutic use.",
        "molecules": ["Lr-262"],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Rutherfordium": {
        "symbol": "Rf", "atomic_number": 104, "atomic_mass": 267.00, "electron_config": "[Rn] 5f¹⁴ 6d² 7s²",
        "category": "Transition metal", "period": 7, "group": 4,
        "theory": "Rutherfordium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Dubnium": {
        "symbol": "Db", "atomic_number": 105, "atomic_mass": 268.00, "electron_config": "[Rn] 5f¹⁴ 6d³ 7s²",
        "category": "Transition metal", "period": 7, "group": 5,
        "theory": "Dubnium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Seaborgium": {
        "symbol": "Sg", "atomic_number": 106, "atomic_mass": 271.00, "electron_config": "[Rn] 5f¹⁴ 6d⁴ 7s²",
        "category": "Transition metal", "period": 7, "group": 6,
        "theory": "Seaborgium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Bohrium": {
        "symbol": "Bh", "atomic_number": 107, "atomic_mass": 274.00, "electron_config": "[Rn] 5f¹⁴ 6d⁵ 7s²",
        "category": "Transition metal", "period": 7, "group": 7,
        "theory": "Bohrium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Hassium": {
        "symbol": "Hs", "atomic_number": 108, "atomic_mass": 277.00, "electron_config": "[Rn] 5f¹⁴ 6d⁶ 7s²",
        "category": "Transition metal", "period": 7, "group": 8,
        "theory": "Hassium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Meitnerium": {
        "symbol": "Mt", "atomic_number": 109, "atomic_mass": 278.00, "electron_config": "[Rn] 5f¹⁴ 6d⁷ 7s²",
        "category": "Transition metal", "period": 7, "group": 9,
        "theory": "Meitnerium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Darmstadtium": {
        "symbol": "Ds", "atomic_number": 110, "atomic_mass": 281.00, "electron_config": "[Rn] 5f¹⁴ 6d⁸ 7s²",
        "category": "Transition metal", "period": 7, "group": 10,
        "theory": "Darmstadtium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Roentgenium": {
        "symbol": "Rg", "atomic_number": 111, "atomic_mass": 282.00, "electron_config": "[Rn] 5f¹⁴ 6d⁹ 7s²",
        "category": "Transition metal", "period": 7, "group": 11,
        "theory": "Roentgenium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Copernicium": {
        "symbol": "Cn", "atomic_number": 112, "atomic_mass": 285.00, "electron_config": "[Rn] 5f¹⁴ 6d¹⁰ 7s²",
        "category": "Transition metal", "period": 7, "group": 12,
        "theory": "Copernicium is synthetic with very short half-life. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Nihonium": {
        "symbol": "Nh", "atomic_number": 113, "atomic_mass": 286.00, "electron_config": "[Rn] 5f¹⁴ 6d¹⁰ 7s² 7p¹",
        "category": "Post-transition metal", "period": 7, "group": 13,
        "theory": "Nihonium is synthetic and extremely unstable. No medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Flerovium": {
        "symbol": "Fl", "atomic_number": 114, "atomic_mass": 289.00, "electron_config": "[Rn] 5f¹⁴ 6d¹⁰ 7s² 7p²",
        "category": "Post-transition metal", "period": 7, "group": 14,
        "theory": "Flerovium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Moscovium": {
        "symbol": "Mc", "atomic_number": 115, "atomic_mass": 290.00, "electron_config": "[Rn] 5f¹⁴ 6d¹⁰ 7s² 7p³",
        "category": "Post-transition metal", "period": 7, "group": 15,
        "theory": "Moscovium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Livermorium": {
        "symbol": "Lv", "atomic_number": 116, "atomic_mass": 293.00, "electron_config": "[Rn] 5f¹⁴ 6d¹⁰ 7s² 7p⁴",
        "category": "Post-transition metal", "period": 7, "group": 16,
        "theory": "Livermorium is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Tennessine": {
        "symbol": "Ts", "atomic_number": 117, "atomic_mass": 294.00, "electron_config": "[Rn] 5f¹⁴ 6d¹⁰ 7s² 7p⁵",
        "category": "Halogen", "period": 7, "group": 17,
        "theory": "Tennessine is synthetic. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    },
    "Oganesson": {
        "symbol": "Og", "atomic_number": 118, "atomic_mass": 294.00, "electron_config": "[Rn] 5f¹⁴ 6d¹⁰ 7s² 7p⁶",
        "category": "Noble gas", "period": 7, "group": 18,
        "theory": "Oganesson is synthetic. As the heaviest noble gas, it may have different properties. No biological role or medical use.",
        "molecules": [],
        "chiral_center": False, "is_chiral": False,
        "drugs_containing": []
    }
}

DRUG_DATABASE = {
    "Aspirin": {"smiles": "CC(=O)OC1=CC=CC=C1C(=O)O", "formula": "C₉H₈O₄", "name": "Acetylsalicylic acid"},
    "Ibuprofen": {"smiles": "CC(Cc1ccc(cc1)C(C)(C)C(=O)O)C", "formula": "C₁₃H₁₈O₂", "name": "Ibuprofen"},
    "Caffeine": {"smiles": "Cn1cnc2c1c(=O)n(c(=O)n2C)C", "formula": "C₈H₁₀N₄O₂", "name": "Caffeine"},
    "Glucose": {"smiles": "C(C1C(C(C(C1O)O)O)O)O", "formula": "C₆H₁₂O₆", "name": "D-Glucose"},
    "Cholesterol": {"smiles": "CC(C)CCC(C)C1CCC2C3C(C)CCCC2(C)C3CCC1C=C1CCCC1", "formula": "C₂₇H₄₆O", "name": "Cholesterol"},
    "Penicillin": {"smiles": "CC1(C)SC2C(NC(=O)C2C(=O)O)C(=O)O", "formula": "C₁₆H₁₈N₂O₄S", "name": "Benzylpenicillin"},
    "Morphine": {"smiles": "CN1CC2C3C4C5C(O3)C(CC2C1)C5C(C4)C=CC2NCCO", "formula": "C₁₇H₁₉NO₃", "name": "Morphine"},
    "Amphetamine": {"smiles": "CC(N)Cc1ccccc1", "formula": "C₉H₁₃N", "name": "Amphetamine"},
    "Estrogen": {"smiles": "CC12CCC3C(C1CCC2O)CCC4=CC(=O)CCC34C", "formula": "C₁₈H₂₄O₂", "name": "Estradiol"},
    "Cortisol": {"smiles": "CC1CCC2C3C(C=CC2=1)C4CCC(C(C4)C(=O)CO)O", "formula": "C₂₁H₃₀O₅", "name": "Cortisol"},
    "Fluoxetine": {"smiles": "CN(C)CCOC1=CC=C(C=C1)C(=O)C(C)C1=CC(=CC=C1)F", "formula": "C₁₇H₁₈F₃NO", "name": "Fluoxetine"},
    "5-Fluorouracil": {"smiles": "Fc1c[nH]c(=O)nc1", "formula": "C₄H₃FN₂O₂", "name": "5-Fluorouracil"},
    "Lithium carbonate": {"smiles": "[Li]OC([Li])=O", "formula": "Li₂CO₃", "name": "Lithium carbonate"},
    "Sodium chloride": {"smiles": "[Na]Cl", "formula": "NaCl", "name": "Sodium chloride"},
    "Chloroquine": {"smiles": "CCN(CC)CCCC(N)c1c[nH]c2ccccc12", "formula": "C₁₈H₂₆ClN₃", "name": "Chloroquine"},
    "Cisplatin": {"smiles": "NCl(NCl)Pt", "formula": "Cl₂H₆N₂Pt", "name": "Cisplatin"},
    "Vitamin B12": {"smiles": "CC1=NC2=NC3=C(CC2N(C1)C)C(=O)OC(CC(C)=NC4=NC(=C)C5C(C5C)=N4)C(CC)NC(=C)NC3C", "formula": "C₆₃H₈₈CoN₁₄O₁₄P", "name": "Cobalamin"},
    "Auranofin": {"smiles": "S(AuP(C)C)CCO", "formula": "C₁₀H₁₉AuO₃PS", "name": "Auranofin"},
    "Warfarin": {"smiles": "CC(=O)CC(c1ccccc1)c1c(-c2ccccc2)cou1", "formula": "C₁₉H₁₆O₄", "name": "Warfarin"},
    "Atorvastatin": {"smiles": "CC(C)C1C(C(=O)O)NC(=O)C1=C(C=CC=C1)C(F)(F)F", "formula": "C₃₃H₃₅FN₂O₅", "name": "Atorvastatin"},
    "Metformin": {"smiles": "CN(C)NC(=N)NC(N)=N", "formula": "C₄H₁₁N₅", "name": "Metformin"},
    "Omeprazole": {"smiles": "COc1ncnc2C(C)N=C(NS(=O)(=O)OC)C2c1C", "formula": "C₁₇H₁₉N₃O₃S", "name": "Omeprazole"},
    "Acetaminophen": {"smiles": "CC(=O)Nc1ccc(O)cc1", "formula": "C₈H₉NO₂", "name": "Acetaminophen"},
    "LSD": {"smiles": "CCN(CC)C(=O)C1C2C=CC3C1N(C2)C3CCC4CNC4", "formula": "C₂₀H₂₅N₃O", "name": "Lysergic acid diethylamide"},
    "Dopamine": {"smiles": "NCCc1ccc(O)cc1O", "formula": "C₈H₁₁NO₂", "name": "Dopamine"},
    "Serotonin": {"smiles": "NCCc1c[nH]c2ccccc12O", "formula": "C₁₀H₁₂N₂O", "name": "Serotonin"},
    "Adrenaline": {"smiles": "CNCC(O)c1ccc(O)cc1O", "formula": "C₉H₁₃NO₃", "name": "Epinephrine"},
    "Insulin": {"smiles": "FNFNFNFN", "formula": "C₂₅₇H₃₈₃N₆₅O₇₇S₆", "name": "Insulin"},
    "Hemoglobin": {"smiles": "FNFNFNFN", "formula": "C₃₄₅₂H₄₆₆₀Fe₄N₈₁₂O₈₁₂S₈", "name": "Hemoglobin"},
    "Testosterone": {"smiles": "CC12CCC3C(C1CCC2O)CCC4=CC(=O)CCC34C", "formula": "C₁₉H₂₈O₂", "name": "Testosterone"},
    "Progesterone": {"smiles": "CC1CCC2C3C(C=CC2=1)C4CCC(C(C4)C(=O)CO)OCC(=O)C", "formula": "C₂₁H₃₀O₂", "name": "Progesterone"}
}

DRUGS_BY_ELEMENT = {
    "Carbon": ["Aspirin", "Ibuprofen", "Caffeine", "Glucose", "Cholesterol", "Penicillin", "Morphine", "Amphetamine", "Estrogen", "Cortisol", "Fluoxetine", "Warfarin", "Atorvastatin", "Omeprazole", "Acetaminophen", "Dopamine", "Serotonin", "Adrenaline", "Testosterone", "Progesterone"],
    "Hydrogen": ["Water", "Methane", "Ammonia", "All organic molecules"],
    "Oxygen": ["Aspirin", "Ibuprofen", "Estrogen", "Cortisol", "Acetaminophen", "Dopamine", "Serotonin", "Adrenaline"],
    "Nitrogen": ["Caffeine", "Penicillin", "Morphine", "Amphetamine", "Chloroquine", "Metformin", "Omeprazole", "Dopamine", "Serotonin"],
    "Iron": ["Hemoglobin", "Ferric sulfate"],
    "Cobalt": ["Vitamin B12"],
    "Sulfur": ["Penicillin", "Cystine", "Methionine", "Warfarin"],
    "Fluorine": ["Fluoxetine", "5-Fluorouracil", "Atorvastatin"],
    "Chlorine": ["Chloroquine"],
    "Platinum": ["Cisplatin"],
    "Gold": ["Auranofin"],
    "Lithium": ["Lithium carbonate"],
    "Iodine": ["Thyroxine", "Liothyronine"]
}

ELEMENT_NAMES = list(ELEMENTS_DATA.keys())
DRUG_NAMES = list(DRUG_DATABASE.keys())

ALL_SEARCH_TERMS = ELEMENT_NAMES + DRUG_NAMES