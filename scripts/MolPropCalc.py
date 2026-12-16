from scripts.utils import *

RDLogger.DisableLog('rdApp.warning')


def calculate_properties(smiles):

    mol = Chem.MolFromSmiles(smiles.strip())

    if mol is None or mol.GetNumAtoms() == 0:
        return None

    properties = {

        # Identity
        "Molecular Formula": rdMolDescriptors.CalcMolFormula(mol),
        "InChI": Chem.MolToInchi(mol),
        "InChIKey": Chem.MolToInchiKey(mol),

        # Composition
        "Molecular Weight": Descriptors.MolWt(mol),
        "Exact Molecular Weight": Descriptors.ExactMolWt(mol),
        "Atom Count": mol.GetNumAtoms(),
        "Atomic Symbols": [
            atom.GetSymbol() for atom in mol.GetAtoms()
        ],
        "Atomic Numbers": [
            atom.GetAtomicNum() for atom in mol.GetAtoms()
        ],

        # Structural Properties
        "Structure": Draw.MolToImage(mol, size=(400, 300)),
        "Bond Count": mol.GetNumBonds(),
        "Ring Count": rdMolDescriptors.CalcNumRings(mol),
        "Aromatic Ring Count": rdMolDescriptors.CalcNumAromaticRings(mol),
        "Chiral Centers": Chem.FindMolChiralCenters(
            mol, includeUnassigned=True
        ),
        "Rotatable Bonds": rdMolDescriptors.CalcNumRotatableBonds(mol),

        # Physicochemical Properties
        "LogP": Descriptors.MolLogP(mol),
        "TPSA": rdMolDescriptors.CalcTPSA(mol),
        "Formal Charge": Chem.GetFormalCharge(mol),
        "Molar Refractivity": Descriptors.MolMR(mol),

        # Intermolecular Interactions
        "Hydrogen Bond Donors": rdMolDescriptors.CalcNumHBD(mol),
        "Hydrogen Bond Acceptors": rdMolDescriptors.CalcNumHBA(mol)
    }

    return properties
