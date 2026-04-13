from rdkit import Chem
from rdkit.Chem import AllChem, Draw, Descriptors
from rdkit.Chem.Draw import rdMolDraw2D
from rdkit import RDLogger
import warnings

RDLogger.logger().setLevel(RDLogger.ERROR)
warnings.filterwarnings('ignore')

def create_3d_molecule(smiles):
    try:
        mol = Chem.MolFromSmiles(smiles)
        if mol is None:
            return None, "Invalid SMILES string"
        
        mol = Chem.AddHs(mol)
        params = AllChem.ETKDG()
        params.randomSeed = 42
        result = AllChem.EmbedMolecule(mol, params)
        
        if result == -1:
            params.useRandomCoords = True
            AllChem.EmbedMolecule(mol, params)
        
        AllChem.MMFFOptimizeMolecule(mol)
        
        return mol, "success"
    except Exception as e:
        return None, str(e)

def get_chiral_centers(mol):
    try:
        chiral_tags = Chem.rdMolDescriptors.FindChiralCenters(mol)
        return len([c for c in chiral_tags if c[1] > 0])
    except:
        return 0

def find_potential_chiral_centers(mol):
    potential = []
    try:
        for atom in mol.GetAtoms():
            if atom.GetSymbol() == 'C' and atom.GetTotalDegree() == 4:
                neighbors = [n.GetSymbol() for n in atom.GetNeighbors()]
                neighbor_set = set(neighbors)
                
                if len(neighbor_set) >= 3:
                    potential.append({
                        'atom_idx': atom.GetIdx(),
                        'element': 'C',
                        'neighbors': neighbors,
                        'unique_groups': list(neighbor_set),
                        'note': 'potential chiral center'
                    })
                elif len(neighbor_set) == 2:
                    has_two_different = True
                    for n in atom.GetNeighbors():
                        bonds_to_n = []
                        for bond in atom.GetBonds():
                            if bond.GetOtherAtom(atom) == n:
                                bonds_to_n.append(str(bond.GetBondType()))
                        bonds_set = set(bonds_to_n)
                        if len(bonds_set) < 2:
                            has_two_different = False
                            break
                    
                    if has_two_different:
                        potential.append({
                            'atom_idx': atom.GetIdx(),
                            'element': 'C',
                            'neighbors': neighbors,
                            'unique_groups': list(neighbor_set),
                            'note': 'potential chiral (double bond + different groups)'
                        })
    except:
        pass
    return potential

def get_chiral_center_details(mol):
    try:
        chiral_info = []
        chiral_tags = Chem.rdMolDescriptors.FindChiralCenters(mol)
        
        for atom_idx, chiral_tag in chiral_tags:
            if chiral_tag > 0:
                atom = mol.GetAtomWithIdx(atom_idx)
                chiral_info.append({
                    'atom_idx': atom_idx,
                    'element': atom.GetSymbol(),
                    'chiral_tag': chiral_tag,
                    'type': 'assigned_chiral'
                })
        
        potential = find_potential_chiral_centers(mol)
        for p in potential:
            already = any(c['atom_idx'] == p['atom_idx'] for c in chiral_info)
            if not already:
                chiral_info.append(p)
        
        return chiral_info
    except:
        return []

def get_carbon_atoms(mol):
    carbon_atoms = []
    for atom in mol.GetAtoms():
        if atom.GetSymbol() == 'C':
            carbon_atoms.append(atom.GetIdx())
    return carbon_atoms

def get_molecular_formula(mol):
    formula = ""
    for atom in mol.GetAtoms():
        element = atom.GetSymbol()
        count = sum(1 for a in mol.GetAtoms() if a.GetSymbol() == element)
        if element not in formula:
            formula += element
            if count > 1:
                formula += str(count)
    return formula

def get_mol_stats(mol):
    try:
        stats = {
            'num_atoms': mol.GetNumAtoms(),
            'num_bonds': mol.GetNumBonds(),
            'num_chiral_centers': get_chiral_centers(mol),
            'num_carbons': len(get_carbon_atoms(mol)),
            'mw': round(Descriptors.MolWt(mol), 2),
            'formula': get_molecular_formula(mol),
            'num_rotatable_bonds': Descriptors.NumRotatableBonds(mol),
            'hbd': Descriptors.NumHDonors(mol),
            'hba': Descriptors.NumHAcceptors(mol)
        }
        return stats
    except Exception as e:
        return {
            'num_atoms': 0,
            'num_bonds': 0,
            'num_chiral_centers': 0,
            'num_carbons': 0,
            'mw': 0,
            'formula': '',
            'num_rotatable_bonds': 0,
            'hbd': 0,
            'hba': 0
        }

def get_atom_highlights(mol):
    highlights = {}
    
    for atom in mol.GetAtoms():
        if atom.GetSymbol() == 'C':
            atom_idx = atom.GetIdx()
            neighbors = [a.GetIdx() for a in atom.GetNeighbors()]
            
            if len(set(neighbors)) >= 3 and atom.GetTotalDegree() == 4:
                highlights[atom_idx] = [0.3, 0.7, 0.3, 0.4]
    
    for atom_idx, chiral in Chem.rdMolDescriptors.FindChiralCenters(mol):
        if chiral > 0:
            highlights[atom_idx] = [0.8, 0.2, 0.8, 0.5]
    
    return highlights

def generate_molblock(mol):
    try:
        return Chem.MolToMolBlock(mol)
    except:
        return None

def get_confidence_score(mol):
    try:
        num_heavy = mol.GetNumHeavyAtoms()
        chiral = get_chiral_centers(mol)
        rotatable = Descriptors.NumRotatableBonds(mol)
        
        score = 0
        if num_heavy > 0:
            score += 20
        if chiral > 0:
            score += 30
        if num_heavy > 5:
            score += 20
        if num_heavy > 10:
            score += 15
        if num_heavy > 20:
            score += 15
        
        return min(score, 100)
    except:
        return 0