import streamlit as st
from stmol import showmol
import py3Dmol
import pandas as pd
import requests

from data.elements_data import ELEMENTS_DATA, DRUG_DATABASE, DRUGS_BY_ELEMENT, ELEMENT_NAMES, DRUG_NAMES, ALL_SEARCH_TERMS
from data.chirality_theory import CHIRALITY_THEORY, CHIRAL_MOLECULES, ELEMENT_CHIRALITY_NOTES
from data.quiz_questions import QUIZ_QUESTIONS, get_quiz_for_element, get_quiz_for_drug
from utils.molecule_utils import (
    create_3d_molecule, get_chiral_centers, get_chiral_center_details,
    get_carbon_atoms, get_mol_stats, generate_molblock, get_confidence_score,
    find_potential_chiral_centers
)
from utils.pubchem_utils import get_smiles_from_pubchem, get_molecular_properties

st.set_page_config(page_title="MolecularViz 3D", page_icon="", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 100%); }
    h1, h2, h3 { color: #00ffcc !important; text-shadow: 0 0 10px rgba(0,255,204,0.3); }
    .stMarkdown, p { color: #e0e0e0 !important; }
    .stTextInput > div > div > input { background: #1a1a2e !important; color: #fff !important; border: 1px solid #00ffcc !important; }
    .stButton > button { background: linear-gradient(90deg, #00cc99, #00ffcc) !important; color: #000 !important; font-weight: bold !important; }
    .quiz-card { background: #1a1a2e; border: 2px solid #00ffcc; border-radius: 10px; padding: 15px; margin: 10px 0; }
    .theory-box { background: #121212; border-left: 4px solid #00ffcc; padding: 15px; margin: 10px 0; border-radius: 0 10px 10px 0; }
    .stat-box { background: #1a1a2e; border: 1px solid #333; border-radius: 8px; padding: 10px; text-align: center; }
    .highlight-carbon { color: #4CAF50 !important; font-weight: bold; }
    .highlight-chiral { color: #E91E63 !important; font-weight: bold; }
    .element-badge { background: #00ffcc; color: #000; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
    .drug-badge { background: #E91E63; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
    div[data-testid="stExpander"] { background: #1a1a2e !important; border: 1px solid #00ffcc !important; }
    .stExpander > div > div > summary { color: #00ffcc !important; }
    .css-1d391kg { background: #121212 !important; }
</style>
""", unsafe_allow_html=True)

def init_session_state():
    if 'quiz_score' not in st.session_state:
        st.session_state.quiz_score = 0
    if 'quiz_answered' not in st.session_state:
        st.session_state.quiz_answered = False
    if 'current_quiz_index' not in st.session_state:
        st.session_state.current_quiz_index = 0
    if 'search_type' not in st.session_state:
        st.session_state.search_type = None

def search_element_or_drug(query):
    if not query or not query.strip():
        return None, None
    
    query_lower = query.strip().lower()
    
    for name in DRUG_NAMES:
        if name.lower() == query_lower:
            return 'drug', name
    
    for name in ELEMENT_NAMES:
        if name.lower() == query_lower:
            return 'element', name
    
    for name in DRUG_NAMES:
        if query_lower in name.lower():
            return 'drug', name
    
    for name in ELEMENT_NAMES:
        if query_lower in name.lower():
            return 'element', name
    
    return None, None

def render_3d_viewer(molblock, width=500, height=400, spin=False):
    if not molblock:
        return None
    
    try:
        view = py3Dmol.view(width=width, height=height)
        view.addModel(molblock, 'sdf')
        view.setStyle({'stick': {'radius': 0.15}, 'sphere': {'scale': 0.3}})
        view.setBackgroundColor('#0a0a0a')
        view.zoomTo()
        view.spin(spin)
        
        view.addResidue(['stick', {'colin': 'white'}])
        
        return view
    except:
        return None

def render_3d_viewer_with_highlights(mol, molblock, chiral_info, carbon_atoms, width=500, height=400, spin=False):
    if not molblock or not mol:
        return None
    
    try:
        view = py3Dmol.view(width=width, height=height)
        view.addModel(molblock, 'sdf')
        
        view.setStyle({'stick': {'radius': 0.12}, 'sphere': {'scale': 0.25}})
        
        for atom in mol.GetAtoms():
            idx = atom.GetIdx()
            symbol = atom.GetSymbol()
            
            if symbol == 'C':
                view.addStyle({'serial': idx},
                    {'sphere': {'color': '#4CAF50', 'scale': 0.4}})
            
            elif symbol in ['N', 'O', 'S']:
                color = '#2196F3' if symbol == 'N' else '#FF5722' if symbol == 'O' else '#FFC107'
                view.addStyle({'serial': idx},
                    {'sphere': {'color': color, 'scale': 0.35}})
        
        for chiral in chiral_info:
            idx = chiral['atom_idx']
            view.addStyle({'serial': idx},
                {'sphere': {'color': '#E91E63', 'scale': 0.5}})
        
        view.setBackgroundColor('#0a0a0a')
        view.zoomTo()
        view.spin(spin)
        
        return view
    except Exception as e:
        return None

def display_element_info(element_name):
    if element_name not in ELEMENTS_DATA:
        st.error(f"Element {element_name} not found")
        return
    
    elem = ELEMENTS_DATA[element_name]
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Atomic Number", elem['atomic_number'])
    with col2:
        st.metric("Atomic Mass", f"{elem['atomic_mass']:.3f}")
    with col3:
        st.metric("Period", elem['period'])
    with col4:
        st.metric("Group", elem['group'])
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Electron Config", elem['electron_config'])
    with col2:
        st.metric("Category", elem['category'])
    
    with st.expander("Theory", expanded=True):
        st.markdown(f"<div class='theory-box'>{elem['theory']}</div>", unsafe_allow_html=True)
    
    with st.expander("Molecules Containing This Element", expanded=True):
        if elem['molecules']:
            for mol in elem['molecules']:
                st.write(f"- {mol}")
        else:
            st.write("No common molecules listed")
    
    with st.expander("Drugs Containing This Element", expanded=False):
        if elem.get('drugs_containing'):
            for drug in elem['drugs_containing']:
                st.write(f"- {drug}")
        else:
            st.write("No drugs listed")
    
    with st.expander("Chirality", expanded=True):
        st.markdown(f"**Can form chiral centers:** {elem['is_chiral']}")
        st.markdown(f"**Is itself chiral:** {elem['chiral_center']}")
        
        if element_name in ELEMENT_CHIRALITY_NOTES:
            st.write(ELEMENT_CHIRALITY_NOTES[element_name])

def display_drug_info(drug_name):
    if drug_name not in DRUG_DATABASE:
        st.error(f"Drug {drug_name} not found")
        return
    
    drug = DRUG_DATABASE[drug_name]
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Name", drug['name'])
    with col2:
        st.metric("Formula", drug['formula'])
    
    st.subheader("Chirality Analysis")
    st.markdown("**Note:** Chirality analysis available for molecules with 3D structure")
    
    if drug_name in CHIRAL_MOLECULES:
        chiral_data = CHIRAL_MOLECULES[drug_name]
        st.write(f"Chiral Carbons: {chiral_data.get('chiral_carbons', 0)}")
        st.write(chiral_data.get('description', ''))
        
        if chiral_data.get('enantiomers'):
            with st.expander("Enantiomers", expanded=False):
                for enant, desc in chiral_data['enantiomers'].items():
                    st.markdown(f"**{enant}:** {desc}")

def display_quiz(quiz_data, quiz_key):
    if not quiz_data:
        st.warning("No quiz available for this item")
        return
    
    if st.session_state.quiz_answered:
        st.success(f"Score: {st.session_state.quiz_score}/{len(quiz_data)}")
        if st.button("Try Again"):
            st.session_state.quiz_score = 0
            st.session_state.quiz_answered = False
            st.session_state.current_quiz_index = 0
        return
    
    idx = st.session_state.current_quiz_index
    if idx >= len(quiz_data):
        st.success(f"Quiz Complete! Score: {st.session_state.quiz_score}/{len(quiz_data)}")
        st.session_state.quiz_answered = True
        return
    
    q = quiz_data[idx]
    st.markdown(f"### Question {idx + 1}/{len(quiz_data)}")
    st.markdown(f"**{q['question']}**")
    
    options = q['options']
    selected = st.radio("Select answer:", options, key=f"quiz_{quiz_key}_{idx}")
    
    if st.button("Submit Answer"):
        if selected == options[q['correct']]:
            st.session_state.quiz_score += 1
            st.success("Correct!")
        else:
            st.error(f"Wrong! The answer is: {options[q['correct']]}")
        
        st.session_state.current_quiz_index += 1
        st.rerun()

def main():
    init_session_state()
    
    st.title("MolecularViz 3D - Interactive Visualization")
    st.markdown("---")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        search_query = st.text_input("Search Element or Drug:", placeholder="e.g., Carbon, Aspirin, Caffeine, or Carbon")
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        spin_mode = st.checkbox("Spin Mode", value=False)
    
    if not search_query:
        st.info("Enter an element name (e.g., Carbon, Oxygen, Iron) or drug name (e.g., Aspirin, Caffeine) above")
        return
    
    search_type, result_name = search_element_or_drug(search_query)
    
    if search_type == 'element':
        display_element_info(result_name)
        return
    
    elif search_type == 'drug':
        drug_data = DRUG_DATABASE.get(result_name)
        if drug_data:
            smiles = drug_data['smiles']
        else:
            smiles = get_smiles_from_pubchem(result_name)
        
        if not smiles:
            st.error(f"Could not find SMILES for {result_name}")
            return
        
        mol, status = create_3d_molecule(smiles)
        
        if mol is None:
            st.error(f"Error creating 3D molecule: {status}")
            return
        
        molblock = generate_molblock(mol)
        stats = get_mol_stats(mol)
        chiral_info = get_chiral_center_details(mol)
        carbon_atoms = get_carbon_atoms(mol)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader(f"3D Structure: {result_name}")
            st.caption("Rotate: Click-drag | Zoom: Scroll | Pan: Shift+drag")
            
            view = render_3d_viewer_with_highlights(mol, molblock, chiral_info, carbon_atoms, 
                                           width=400, height=350, spin=spin_mode)
            if view:
                showmol(view, height=350, width=400)
            else:
                st.error("Could not render 3D viewer")
        
        with col2:
            st.subheader("Molecular Properties")
            
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric("Atoms", stats['num_atoms'])
            with col_b:
                st.metric("Bonds", stats['num_bonds'])
            
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric("Chiral Centers", stats['num_chiral_centers'])
            with col_b:
                st.metric("Carbon Atoms", stats['num_carbons'])
            
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric("Mol. Weight", stats['mw'])
            with col_b:
                st.metric("Formula", stats['formula'])
            
            col_a, col_b = st.columns(2)
            with col_a:
                st.metric("H-Bond Donors", stats['hbd'])
            with col_b:
                st.metric("H-Bond Acceptors", stats['hba'])
            
            if chiral_info:
                st.subheader("Chiral Centers Found:")
                for chiral in chiral_info:
                    note = chiral.get('note', 'chiral')
                    st.success(f"✓ Chiral center at atom {chiral['atom_idx']} ({chiral['element']}) - {note}")
        
        st.markdown("---")
        
        col_left, col_right = st.columns([1, 1])
        
        with col_left:
            with st.expander("Theory", expanded=True):
                st.markdown(CHIRALITY_THEORY['introduction'])
                
                if result_name in DRUG_DATABASE:
                    formula = DRUG_DATABASE[result_name].get('formula', '')
                    if 'C' in formula:
                        st.markdown("\n### Carbon in This Molecule")
                        st.markdown(ELEMENT_CHIRALITY_NOTES.get('Carbon', ''))
            
            if result_name in CHIRAL_MOLECULES:
                with st.expander("Chirality Details", expanded=True):
                    chiral_data = CHIRAL_MOLECULES[result_name]
                    st.markdown(f"**Chiral carbons:** {chiral_data.get('chiral_carbons', 0)}")
                    st.markdown(chiral_data.get('description', ''))
        
        with col_right:
            with st.expander("Take Quiz", expanded=True):
                quiz_data = get_quiz_for_drug(result_name)
                display_quiz(quiz_data, result_name)
    
    else:
        st.subheader("Search Results")
        st.write(f"No exact match found for '{search_query}'")
        
        st.write("### Did you mean?")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Elements:**")
            for name in ELEMENT_NAMES[:10]:
                if search_query.lower() in name.lower():
                    st.write(f"- {name}")
        
        with col2:
            st.markdown("**Drugs:**")
            for name in DRUG_NAMES[:10]:
                if search_query.lower() in name.lower():
                    st.write(f"- {name}")

if __name__ == "__main__":
    main()