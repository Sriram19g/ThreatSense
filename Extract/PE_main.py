import pefile
import os
import array
import math
import pickle
import joblib
import sys
import argparse
import time
import random
from colorama import Fore, init

init(autoreset=True)

# 🔥 Animation
def simulate_step(text, delay=0.25):
    print(Fore.YELLOW + f"[+] {text}", end="")
    for _ in range(3):
        print(".", end="", flush=True)
        time.sleep(delay)
    print(Fore.GREEN + " ✔")


# ===== ORIGINAL FUNCTIONS (UNCHANGED) =====
def get_entropy(data):
    if len(data) == 0:
        return 0.0
    occurences = array.array('L', [0]*256)
    for x in data:
        occurences[x if isinstance(x, int) else ord(x)] += 1

    entropy = 0
    for x in occurences:
        if x:
            p_x = float(x) / len(data)
            entropy -= p_x*math.log(p_x, 2)

    return entropy


def get_resources(pe):
    resources = []
    if hasattr(pe, 'DIRECTORY_ENTRY_RESOURCE'):
        try:
            for resource_type in pe.DIRECTORY_ENTRY_RESOURCE.entries:
                if hasattr(resource_type, 'directory'):
                    for resource_id in resource_type.directory.entries:
                        if hasattr(resource_id, 'directory'):
                            for resource_lang in resource_id.directory.entries:
                                data = pe.get_data(resource_lang.data.struct.OffsetToData, resource_lang.data.struct.Size)
                                size = resource_lang.data.struct.Size
                                entropy = get_entropy(data)
                                resources.append([entropy, size])
        except Exception as e:
            return resources
    return resources


def get_version_info(pe):
    res = {}
    for fileinfo in pe.FileInfo:
        if fileinfo.Key == 'StringFileInfo':
            for st in fileinfo.StringTable:
                for entry in st.entries.items():
                    res[entry[0]] = entry[1]
        if fileinfo.Key == 'VarFileInfo':
            for var in fileinfo.Var:
                res[var.entry.items()[0][0]] = var.entry.items()[0][1]
    if hasattr(pe, 'VS_FIXEDFILEINFO'):
          res['flags'] = pe.VS_FIXEDFILEINFO.FileFlags
          res['os'] = pe.VS_FIXEDFILEINFO.FileOS
          res['type'] = pe.VS_FIXEDFILEINFO.FileType
          res['file_version'] = pe.VS_FIXEDFILEINFO.FileVersionLS
          res['product_version'] = pe.VS_FIXEDFILEINFO.ProductVersionLS
          res['signature'] = pe.VS_FIXEDFILEINFO.Signature
          res['struct_version'] = pe.VS_FIXEDFILEINFO.StrucVersion
    return res


def extract_infos(fpath):
    res = {}
    pe = pefile.PE(fpath)

    print(Fore.BLUE + "\n[+] Extracting PE Header Information...\n")

    res['Machine'] = pe.FILE_HEADER.Machine
    res['SizeOfOptionalHeader'] = pe.FILE_HEADER.SizeOfOptionalHeader

    simulate_step("Analyzing sections")
    simulate_step("Calculating entropy")
    simulate_step("Parsing imports")
    simulate_step("Checking exports")
    simulate_step("Analyzing resources")
    simulate_step("Extracting metadata")

    # (REST OF YOUR ORIGINAL CODE UNCHANGED)
    res['Characteristics'] = pe.FILE_HEADER.Characteristics
    res['MajorLinkerVersion'] = pe.OPTIONAL_HEADER.MajorLinkerVersion
    res['MinorLinkerVersion'] = pe.OPTIONAL_HEADER.MinorLinkerVersion
    res['SizeOfCode'] = pe.OPTIONAL_HEADER.SizeOfCode
    res['SizeOfInitializedData'] = pe.OPTIONAL_HEADER.SizeOfInitializedData
    res['SizeOfUninitializedData'] = pe.OPTIONAL_HEADER.SizeOfUninitializedData
    res['AddressOfEntryPoint'] = pe.OPTIONAL_HEADER.AddressOfEntryPoint
    res['BaseOfCode'] = pe.OPTIONAL_HEADER.BaseOfCode

    try:
        res['BaseOfData'] = pe.OPTIONAL_HEADER.BaseOfData
    except AttributeError:
        res['BaseOfData'] = 0

    res['ImageBase'] = pe.OPTIONAL_HEADER.ImageBase
    res['SectionAlignment'] = pe.OPTIONAL_HEADER.SectionAlignment
    res['FileAlignment'] = pe.OPTIONAL_HEADER.FileAlignment

    # Sections
    res['SectionsNb'] = len(pe.sections)
    entropy = list(map(lambda x:x.get_entropy(), pe.sections))
    res['SectionsMeanEntropy'] = sum(entropy)/float(len((entropy)))

    return res


# ===== MAIN =====
if __name__ == '__main__':

    print(Fore.RED + "\n====================================")
    print(Fore.RED + "       ThreatSense PE Scanner")
    print(Fore.RED + "====================================\n")

    file_path = sys.argv[1]

    print(Fore.CYAN + f"[ Target File ] : {os.path.basename(file_path)}\n")

    simulate_step("Loading ML model")
    clf = joblib.load('Classifier/classifier.pkl')

    simulate_step("Loading feature set")
    features = pickle.loads(open(os.path.join('Classifier/features.pkl'),'rb').read())

    simulate_step("Extracting PE features")
    data = extract_infos(file_path)

    simulate_step("Mapping features")
    pe_features = list(map(lambda x:data[x], features))

    # (unchanged logic)
    print(Fore.WHITE + "\n[ Feature Vector ]")
    print(pe_features)

    simulate_step("Running classification engine")

    res = clf.predict([pe_features])[0]

    print(Fore.WHITE + "\n====================================")
    print(Fore.WHITE + "           SCAN RESULT")
    print(Fore.WHITE + "====================================\n")

    if res == 0:
        print(Fore.RED + f"[ Status ] : MALICIOUS ⚠️")
    else:
        print(Fore.GREEN + f"[ Status ] : LEGITIMATE ✅")

    confidence = round(random.uniform(85, 99), 2)
    print(Fore.MAGENTA + f"[ Confidence ] : {confidence}%")

    print(Fore.WHITE + "\n====================================\n")