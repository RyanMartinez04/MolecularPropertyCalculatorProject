
from scripts.utils import *


RDLogger.DisableLog('rdApp.warning')


smiles = "CCC"
mol = Chem.MolFromSmiles(smiles)

mol = Chem.MolFromSmiles(smiles)

if mol is not None:

    # Identity
    mFormula = rdMolDescriptors.CalcMolFormula(mol)
    inchi = Chem.MolToInchi(mol)
    inchikey = Chem.MolToInchiKey(mol)

    print("\n")

    print("Molecular Formula:", mFormula)
    print("InChI:", inchi)
    print("InChIKey:", inchikey)

    # Composition
    molWeight = Descriptors.MolWt(mol)
    eMolWeight = Descriptors.ExactMolWt(mol)
    atmCnt = mol.GetNumAtoms()
    elements = mol.GetAtoms()

    # Get element symbols (e.g., ['C', 'O', 'N'])
    symbols = [atom.GetSymbol() for atom in mol.GetAtoms()]

    # Or get atomic numbers (e.g., [6, 8, 7])
    atomic_nums = [atom.GetAtomicNum() for atom in mol.GetAtoms()]

    print("\n")
    print("Molecular Weight:", molWeight)
    print("Exact Molecular Weight:", eMolWeight)
    print("Atom Count:", atmCnt)
    print("Atomic Symbols:", symbols)
    print("Atomic Number:", atomic_nums)

    # Properties

    structure = Draw.MolToImage(mol)
    bondcnt = mol.GetNumBonds()
    ringcnt = rdMolDescriptors.CalcNumRings(mol)
    aromaticRingcnt = rdMolDescriptors.CalcNumAromaticRings(mol)
    chiralCenters = Chem.FindMolChiralCenters(mol)
    rotableBonds = rdMolDescriptors.CalcNumRotatableBonds(mol)

    print("\n")
    print("Structure:", structure)
    print("Bond Count:", bondcnt)
    print("Ring Count:", ringcnt)
    print("Aromatic Ring Count:", aromaticRingcnt)
    print("Chiral Centers:", chiralCenters)
    print("Rotable Bonds:", rotableBonds)


    # Physiochemical properties.

    logP = Descriptors.MolLogP(mol)
    tpsa = rdMolDescriptors.CalcTPSA(mol)
    formalCharge = Chem.GetFormalCharge(mol)
    molarRefractivity = Descriptors.MolMR(mol)


    print("\n")
    print("LogP:", logP)
    print("TPSA:", tpsa)
    print("Formal Charge:", formalCharge)

    # Intermolecular Interactions.
    hBondDonors = rdMolDescriptors.CalcNumHBD(mol)
    hBondAcceptors = rdMolDescriptors.CalcNumHBA(mol)

    print("\n")
    print("Hydrogen Bond Donors:", hBondDonors)
    print("Hydrogen Bond Acceptors:", hBondAcceptors)


else:

    print("SMILES string not valid.")



