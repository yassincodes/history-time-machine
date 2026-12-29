"""Ties every landmark of the 3D scenes to its entry in the document (carthage.json).
Each scene script calls tag() before it saves; a landmark without an entry stops the script."""
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
# scene name -> entries of the document. The first entry is the main one.
PUNIC = {
 'Temple of Eshmun': 'P24 P25', 'Byrsa citadel': 'P06 P05', 'War harbour': 'P11 P14', "Admiral's Island": 'P12 P13', 'Merchant harbour': 'P15', 'The Tophet': 'P30', 'The great square': 'P22',
 'Senate house': 'P23', 'Temple of Apollo': 'P26', 'Temple of Tanit': 'P27', 'Salammbo chapel': 'P29', 'Iron workshops': 'P42', "Potters' kilns": 'P43', 'Purple dye works': 'P45', "Fuller's shop": 'P44',
 'The spring': 'P46', 'Byrsa cemetery': 'P48 P49', 'Juno cemetery': 'P51', 'Dermech cemetery': 'P52', 'Douimes cemetery': 'P53', 'Theatre hill cemetery': 'P54', 'Odeon hill cemetery': 'P55',
 'Cemetery of the Rabs': 'P56', 'Ard el-Kheraib cemetery': 'P57 P58', 'Roman siege wall': 'P62', 'The siege mole': 'P61'}
ROMAN = {
 'Byrsa forum': 'R04 R03 R05 R08 R09 R10 R11 R13 R15', 'Ruins of the Byrsa': 'R04 R03 R05 R08 R09 R10 R11 R13 R15', 'Great temple': 'R06', 'Judicial basilica': 'R07', 'Temple of the Gens Augusta': 'R16 R17', 'Metroon': 'R19',
 'Theatre': 'R20 M21', 'Odeon': 'R21', 'Antonine Baths': 'R22', 'Amphitheatre': 'R24', 'Circus': 'R26', 'La Malga cisterns': 'R27 I03', 'Bordj Djedid cisterns': 'R28', 'Zaghouan aqueduct': 'R30 I07', 'Aqueduct piers': 'R30 I07',
 'Building with columns': 'R31', 'House of the Horses': 'R33', 'Round monument': 'R32', 'Villa of the Aviary': 'R34', 'House of the Cryptoporticus': 'R35', 'House of the Boar Hunt': 'R37', 'House of the Chariot Race': 'R38',
 'Roman house': 'R39', 'Houses of Amilcar': 'R41', 'House of Scorpianus': 'R42', 'Fountain of the Thousand Amphorae': 'R40', 'Temple of Serapis': 'R46', 'Temple of Juno Caelestis': 'R48', 'Temple of Saturn': 'R49',
 'Kilns and stores': 'R61', 'The old Tophet': 'P30', 'The old war harbour': 'P11 P12', 'Roman round harbour': 'R53 R54 R55 B26', 'Merchant harbour': 'R56 P15', 'Cemetery of the officials': 'R57 R58', 'Old cemetery': 'R60',
 'Damous el Karita': 'B01 B06', 'Second church of Damous el Karita': 'B05', 'Secretarium': 'B07', 'Christian cemetery': 'B28', 'Rotunda of Damous el Karita': 'B02', 'Chapel of Saint Cyprian': 'B23', 'Basilica of Saint Cyprian': 'B08',
 'Dermech basilica': 'B09 B10', 'Second Dermech church': 'B11', 'Third Dermech church': 'B12', 'Church with columns': 'B14', 'Carthagenna church': 'B13', 'House of the Greek Charioteers': 'B15', 'Chapel of Asterius': 'B16',
 'Chapel of Redemptus': 'B17', 'Monastery of Saint Stephen': 'B18', 'Bir el Knissia': 'B19', 'Homes in the theatre': 'B24', 'Graves in the circus': 'B25', 'House of the Lady of Carthage': 'B27',
 'Burned city': 'P32 P33', 'Fallen city': 'R36 I02'}
MODERN = {
 'Fort of Carthage': 'I01', 'Ruins of the fort': 'I01', 'Camp of the Crusaders': 'I08', 'Old cisterns and pits': 'I14', 'Village mosque': 'I02', 'School': 'I02', 'Mosque of Douar Chott': 'I06', 'Turkish fort': 'I10',
 'Zarrouk palace': 'I11 M18', 'Ben Ismail palace': 'I12', 'Chapel of Saint Louis': 'I13', 'House of the White Fathers': 'M03', 'Cathedral of Saint Louis': 'M01', 'Sainte-Monique': 'M07', 'Cemetery of the White Fathers': 'M19',
 'Cross in the arena': 'M20', 'Oceanographic Museum': 'M05', 'Villa Baizeau': 'M09', 'Lycee of Carthage': 'M10', 'American cemetery': 'M08', 'Presidential palace': 'M02', 'Early Christian Museum': 'M04',
 'Magon quarter museum': 'M24', 'Harbour display': 'M25', 'Island of the war harbour': 'P12', 'Raised column': 'M23', 'Malik ibn Anas mosque': 'M06', 'Salammbo station': 'M12', 'Byrsa station': 'M13', 'Dermech station': 'M14',
 'Hannibal station': 'M15', 'Presidence station': 'M16'}
MODELS = {'carthage3_rails': 'M11', 'carthage_steps': 'P39 P33'}  # drawn without a name of its own
# Drawn as streets, walls, water or fields of the scene, not as one building: entry -> how
LINES = {
 'carthage': dict(P01='houses near the shore', P02='wall', P03='wall', P04='wall', P07='gate of the sea wall', P16='channel', P17='quay', P18='channel', P19='channel', P32='houses', P33='houses', P34='houses', P35='houses', P36='houses and fields', P37='houses', P38='houses', P39='streets', P40='street', P41='street', P60='ditches and wall', P63='two camps in the distance'),
 'carthage2': dict(R02='streets', R36='houses', R62='houses', R64='wall', R67='houses'),
 'carthage3': dict(I02='houses', I03='houses', I04='houses', I05='houses', M22='sign', M26='houses and streets')}
def tag(landmarks, *names):
    known = set(re.findall(r'^([PRBIM]\d\d)\|', open(R + 'data/list.txt', encoding='utf8').read(), re.M)); N = {}
    for n in names: N.update(n)
    last = None
    for m in landmarks:
        ids = MODELS.get(m['model']) or (N.get(m['name']) if m.get('name') else last)
        if not ids: raise SystemExit(f"no entry in the document for {m.get('name') or m['model']}: add it to data/list.txt and facts first, then here")
        for i in ids.split():
            if i not in known: raise SystemExit(f'{i} is not in data/list.txt')
        m['doc'] = ids.split()
        if m.get('name'): last = ids
    return landmarks
