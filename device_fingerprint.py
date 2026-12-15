# -*- coding: utf-8 -*-
import hashlib, json, os, random, time, uuid

DEVICE_POOL = [
    ("Xiaomi", "Xiaomi POCO X3", "Adreno (TM) 618", "Android OS 10 / API-29", 29, "QQ3A.200805.001/135998ea76", "Xiaomi/POCOX3/POCOX3:10/QKQ1.200512.002/V12.0.4.0.QJGMIXM:user/release-keys"),
    ("Xiaomi", "Xiaomi POCO X3 Pro", "Adreno (TM) 640", "Android OS 11 / API-30", 30, "RKQ1.200826.002/135998ea76", "Xiaomi/POCOX3Pro/POCOX3Pro:11/RKQ1.200826.002/V12.5.4.0.RJUMIXM:user/release-keys"),
    ("Xiaomi", "Xiaomi POCO X4 Pro 5G", "Adreno (TM) 642L", "Android OS 12 / API-31", 31, "SKQ1.211006.001/135998ea76", "Xiaomi/POCOX4Pro/POCOX4Pro:12/SKQ1.211006.001/V13.0.3.0.SKCMIXM:user/release-keys"),
    ("Xiaomi", "Xiaomi POCO M3", "Adreno (TM) 610", "Android OS 10 / API-29", 29, "QKQ1.200512.002/135998ea76", "Xiaomi/POCOM3/POCOM3:10/QKQ1.200512.002/V12.0.9.0.QJFMIXM:user/release-keys"),
    ("Xiaomi", "Xiaomi POCO M4 Pro", "Mali-G57 MC2", "Android OS 11 / API-30", 30, "RP1A.200720.011/135998ea76", "Xiaomi/POCOM4Pro/POCOM4Pro:11/RP1A.200720.011/V13.0.4.0.SKEMIXM:user/release-keys"),
    ("Xiaomi", "Xiaomi POCO F3", "Adreno (TM) 650", "Android OS 11 / API-30", 30, "RKQ1.200826.002/135998ea76", "Xiaomi/POCOF3/POCOF3:11/RKQ1.200826.002/V12.5.6.0.RKHMIXM:user/release-keys"),
    ("Xiaomi", "Xiaomi POCO F4", "Adreno (TM) 642L", "Android OS 12 / API-31", 31, "SKQ1.211006.001/135998ea76", "Xiaomi/POCOF4/POCOF4:12/SKQ1.211006.001/V13.0.5.0.SLMMIXM:user/release-keys"),
    ("Xiaomi", "Xiaomi POCO F5", "Adreno (TM) 730", "Android OS 13 / API-33", 33, "TKQ1.220829.002/135998ea76", "Xiaomi/POCOF5/POCOF5:13/TKQ1.220829.002/V14.0.4.0.TMRMIXM:user/release-keys"),
    ("Xiaomi", "Redmi Note 10", "Adreno (TM) 610", "Android OS 11 / API-30", 30, "RKQ1.200826.002/135998ea76", "Redmi/Note10/Note10:11/RKQ1.200826.002/V12.5.8.0.RKGMIXM:user/release-keys"),
    ("Xiaomi", "Redmi Note 11", "Adreno (TM) 610", "Android OS 11 / API-30", 30, "RP1A.200720.011/135998ea76", "Redmi/Note11/Note11:11/RP1A.200720.011/V13.0.7.0.SGCMIXM:user/release-keys"),
    ("Xiaomi", "Redmi Note 12", "Adreno (TM) 685", "Android OS 12 / API-31", 31, "SKQ1.211006.001/135998ea76", "Redmi/Note12/Note12:12/SKQ1.211006.001/V14.0.2.0.SMQMIXM:user/release-keys"),
    ("Xiaomi", "Redmi Note 9 Pro", "Adreno (TM) 618", "Android OS 10 / API-29", 29, "QKQ1.200512.002/135998ea76", "Redmi/Note9Pro/Note9Pro:10/QKQ1.200512.002/V12.0.3.0.QJZMIXM:user/release-keys"),
    ("Xiaomi", "Redmi 9A", "PowerVR GE8320", "Android OS 10 / API-29", 29, "QKQ1.200512.002/135998ea76", "Redmi/9A/9A:10/QKQ1.200512.002/V12.0.7.0.QCDMIXM:user/release-keys"),
    ("Xiaomi", "Redmi 12C", "Mali-G52 MC2", "Android OS 12 / API-31", 31, "SKQ1.211006.001/135998ea76", "Redmi/12C/12C:12/SKQ1.211006.001/V14.0.1.0.TCVMIXM:user/release-keys"),
    ("samsung", "SM-A305F", "Adreno (TM) 610", "Android OS 11 / API-30", 30, "RP1A.200720.012/135998ea76", "samsung/a30/a30:11/RP1A.200720.012/A305FXXU7CUG2:user/release-keys"),
    ("samsung", "SM-A515F", "Mali-G72 MP3", "Android OS 12 / API-31", 31, "SP1A.210812.016/135998ea76", "samsung/a51/a51:12/SP1A.210812.016/A515FXXU5CVG2:user/release-keys"),
    ("samsung", "SM-A536B", "Mali-G68 MC4", "Android OS 13 / API-33", 33, "TP1A.220624.014/135998ea76", "samsung/a53/a53:13/TP1A.220624.014/A536BXXU4CVG4:user/release-keys"),
    ("samsung", "SM-A546B", "Mali-G68 MC4", "Android OS 14 / API-34", 34, "UP1A.231005.007/135998ea76", "samsung/a54/a54:14/UP1A.231005.007/A546BXXU2BVG1:user/release-keys"),
    ("samsung", "SM-M315F", "Mali-G72 MP3", "Android OS 12 / API-31", 31, "SP1A.210812.016/135998ea76", "samsung/m31/m31:12/SP1A.210812.016/M315FXXU5CVG3:user/release-keys"),
    ("samsung", "SM-G991B", "Mali-G78 MP14", "Android OS 13 / API-33", 33, "TP1A.220624.014/135998ea76", "samsung/o1s/o1s:13/TP1A.220624.014/G991BXXU4CVG4:user/release-keys"),
    ("samsung", "SM-G998B", "Mali-G78 MP14", "Android OS 14 / API-34", 34, "UP1A.231005.007/135998ea76", "samsung/o3s/o3s:14/UP1A.231005.007/G998BXXU6CVG6:user/release-keys"),
    ("samsung", "SM-S901B", "Xclipse 920", "Android OS 14 / API-34", 34, "UP1A.231005.007/135998ea76", "samsung/r0s/r0s:14/UP1A.231005.007/S901BXXU5CVG3:user/release-keys"),
    ("realme", "RMX2001", "Mali-G76 MC4", "Android OS 11 / API-30", 30, "RP1A.200720.011/135998ea76", "realme/RMX2001/RMX2001:11/RP1A.200720.011/RMX2001_11_A.45:user/release-keys"),
    ("realme", "RMX3085", "Mali-G57 MC2", "Android OS 12 / API-31", 31, "SP1A.210812.016/135998ea76", "realme/RMX3085/RMX3085:12/SP1A.210812.016/RMX3085_12_A.45:user/release-keys"),
    ("realme", "RMX3370", "Adreno (TM) 642L", "Android OS 13 / API-33", 33, "TP1A.220624.014/135998ea76", "realme/RMX3370/RMX3370:13/TP1A.220624.014/RMX3370_13_A.45:user/release-keys"),
    ("realme", "RMX3785", "Mali-G57 MC2", "Android OS 14 / API-34", 34, "UP1A.231005.007/135998ea76", "realme/RMX3785/RMX3785:14/UP1A.231005.007/RMX3785_14_A.45:user/release-keys"),
    ("OPPO", "CPH2185", "PowerVR GE8320", "Android OS 11 / API-30", 30, "RP1A.200720.011/135998ea76", "OPPO/CPH2185/CPH2185:11/RP1A.200720.011/CPH2185_11_A.45:user/release-keys"),
    ("OPPO", "CPH2251", "Mali-G77 MC9", "Android OS 12 / API-31", 31, "SP1A.210812.016/135998ea76", "OPPO/CPH2251/CPH2251:12/SP1A.210812.016/CPH2251_12_A.45:user/release-keys"),
    ("OPPO", "CPH2381", "Mali-G57 MC2", "Android OS 13 / API-33", 33, "TP1A.220624.014/135998ea76", "OPPO/CPH2381/CPH2381:13/TP1A.220624.014/CPH2381_13_A.45:user/release-keys"),
    ("vivo", "vivo 2006", "Adreno (TM) 610", "Android OS 11 / API-30", 30, "RP1A.200720.011/135998ea76", "vivo/2006/2006:11/RP1A.200720.011/PD2006_11_A.45:user/release-keys"),
    ("vivo", "vivo 2140", "Mali-G57 MC2", "Android OS 13 / API-33", 33, "TP1A.220624.014/135998ea76", "vivo/2140/2140:13/TP1A.220624.014/PD2140_13_A.45:user/release-keys"),
    ("iQOO", "I2126", "Adreno (TM) 730", "Android OS 13 / API-33", 33, "TP1A.220624.014/135998ea76", "iQOO/I2126/I2126:13/TP1A.220624.014/PD2126_13_A.45:user/release-keys"),
    ("OnePlus", "GM1900", "Adreno (TM) 640", "Android OS 12 / API-31", 31, "SP1A.210812.016/135998ea76", "OnePlus/GM1900/GM1900:12/SP1A.210812.016/ONEPLUS_GM1900_12_A.45:user/release-keys"),
    ("OnePlus", "IN2010", "Adreno (TM) 650", "Android OS 13 / API-33", 33, "TP1A.220624.014/135998ea76", "OnePlus/IN2010/IN2010:13/TP1A.220624.014/ONEPLUS_IN2010_13_A.45:user/release-keys"),
    ("OnePlus", "CPH2581", "Adreno (TM) 740", "Android OS 14 / API-34", 34, "UP1A.231005.007/135998ea76", "OnePlus/CPH2581/CPH2581:14/UP1A.231005.007/ONEPLUS_CPH2581_14_A.45:user/release-keys"),
    ("motorola", "moto g(30)", "Adreno (TM) 610", "Android OS 12 / API-31", 31, "SP1A.210812.016/135998ea76", "motorola/devon/devon:12/SP1A.210812.016/DEVON_12_A.45:user/release-keys"),
    ("motorola", "moto g(60)", "Adreno (TM) 619", "Android OS 13 / API-33", 33, "TP1A.220624.014/135998ea76", "motorola/rhode2/rhode2:13/TP1A.220624.014/RHODE2_13_A.45:user/release-keys"),
    ("HMD Global", "Nokia 5.3", "Adreno (TM) 610", "Android OS 11 / API-30", 30, "RP1A.200720.011/135998ea76", "HMDGlobal/Captain/Captain:11/RP1A.200720.011/NOKIA_5_3_11_A.45:user/release-keys"),
    ("TECNO", "TECNO KG5", "Mali-G52 MC2", "Android OS 12 / API-31", 31, "SP1A.210812.016/135998ea76", "TECNO/KG5/KG5:12/SP1A.210812.016/KG5_12_A.45:user/release-keys"),
    ("Infinix", "Infinix X682", "Mali-G57 MC2", "Android OS 12 / API-31", 31, "SP1A.210812.016/135998ea76", "Infinix/X682/X682:12/SP1A.210812.016/X682_12_A.45:user/release-keys"),
    ("HUAWEI", "NOH-NX9", "Mali-G78 MP24", "Android OS 12 / API-31", 31, "SP1A.210812.016/135998ea76", "HUAWEI/NOH-NX9/HWNOH:12/SP1A.210812.016/NOH-NX9_12_A.45:user/release-keys"),
    ("google", "Pixel 6", "Mali-G78 MP20", "Android OS 14 / API-34", 34, "UP1A.231005.007/135998ea76", "google/oriole/oriole:14/UP1A.231005.007/9900000:user/release-keys"),
    ("google", "Pixel 7", "Mali-G710 MC10", "Android OS 14 / API-34", 34, "UP1A.231005.007/135998ea76", "google/panther/panther:14/UP1A.231005.007/9900000:user/release-keys"),
    ("Sony", "G8341", "Adreno (TM) 630", "Android OS 10 / API-29", 29, "QQ3A.200805.001/135998ea76", "Sony/G8341/G8341:10/QQ3A.200805.001/G8341_10_A.45:user/release-keys"),
]

IP_RANGES = [("103",4,15),("103",16,31),("27",123,147),("202",134,140),("110",232,235),("114",130,145),("115",127,140),("116",193,204),("117",211,220),("118",179,189),("119",145,156),("120",234,245),("121",58,70),("122",171,180),("123",188,198),("124",179,190),("125",208,215),("180",148,158),("182",66,78),("183",87,98),("58",145,160),("59",145,160),("60",175,190),("61",145,160),("49",51,60),("52",63,72),("54",145,160),("43",130,140),("42",145,160),("41",63,75),("37",186,195),("36",68,80),("34",87,96),("35",185,195),("13",51,60),("14",1,15),("15",51,60),("16",1,15),("18",51,60)]

_PRIVATE = ("10.","172.","192.168.","127.","0.","169.254.","224.","240.")
_RES = [(720,1600),(1080,2400),(1080,2340),(1080,2160),(1080,1920),(1440,3200),(1440,2960),(1440,2560)]
_DEN = ["320","400","420","440","480","560","640"]
_ABI = ["arm64-v8a","armeabi-v7a","armeabi-v7a,arm64-v8a"]
_NET = ["4G","5G","WiFi"]
_CAR = [("Grameenphone","bd-gp","47001"),("Banglalink","bd-bl","47002"),("Robi","bd-rob","47003"),("Airtel","bd-air","47005"),("Teletalk","bd-tt","47004")]

def _is_priv(ip): return any(ip.startswith(p) for p in _PRIVATE)
def _gen_ip():
    for _ in range(20):
        o1,s,e = random.choice(IP_RANGES)
        ip = f"{o1}.{random.randint(s,e)}.{random.randint(0,255)}.{random.randint(1,254)}"
        if not _is_priv(ip): return ip
    return "103.4.0.1"

def _build_fp(uid):
    seed = hashlib.sha256(f"TANVIR_FP_V3:{uid}".encode()).digest()
    rng = random.Random(int.from_bytes(seed[:8],"big"))
    b,m,g,av,al,bi,fp = rng.choice(DEVICE_POOL)
    w,h = rng.choice(_RES); d = rng.choice(_DEN); abi = rng.choice(_ABI)
    net = rng.choice(_NET); cn,cs,cm = rng.choice(_CAR)
    ip = _gen_ip(); did = f"Google|{uuid.uuid4()}"
    return {
        "unique_device_id":did,"device_id":did,
        "android_id":hashlib.sha256(f"{uid}:{did}".encode()).hexdigest()[:16],
        "serial":hashlib.sha256(f"{uid}:serial".encode()).hexdigest()[:16],
        "mac_address":":".join(f"{rng.randint(0,255):02X}" for _ in range(6)),
        "imei":"35"+"".join(str(rng.randint(0,9)) for _ in range(13)),
        "install_id":uuid.uuid4().hex[:16],"brand":b,"model":m,"gpu_renderer":g,
        "system_software":av,"android_version":av,"api_level":str(al),
        "build_id":bi,"fingerprint":fp,"screen_width":str(w),"screen_height":str(h),
        "density":d,"cpu_abi":abi,"network_type":net,"carrier_name":cn,
        "carrier_slug":cs,"carrier_mcc":cm,"client_ip":ip,
        "language":"bn","country":"BD","timezone":"Asia/Dhaka","locale":"bn_BD",
        "font_scale":f"{rng.choice([0.85,0.9,1.0,1.1,1.15,1.2]):.2f}",
        "user_agent":f"Dalvik/2.1.0 (Linux; U; Android {av.split('/')[1].strip() if '/' in av else '12'}; {m} Build/{bi})",
        "created_at":str(int(time.time())),
    }

DEVICES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),"devices.json")
_cache = {"data":None,"ts":0.0}
_TTL = 5.0

def _load():
    now = time.time()
    if _cache["data"] is not None and (now-_cache["ts"])<_TTL: return _cache["data"]
    if os.path.exists(DEVICES_FILE):
        try:
            with open(DEVICES_FILE,"r",encoding="utf-8") as f:
                d = json.load(f)
                if isinstance(d,dict):
                    _cache["data"] = d; _cache["ts"] = now; return d
        except Exception: pass
    _cache["data"] = {}; _cache["ts"] = now; return {}

def _save(devs):
    try:
        tmp = DEVICES_FILE+".tmp"
        with open(tmp,"w",encoding="utf-8") as f: json.dump(devs,f,indent=2)
        os.replace(tmp,DEVICES_FILE); _cache["data"]=devs; _cache["ts"]=time.time()
    except Exception: pass

def get_device_for_uid(uid):
    k = str(uid); devs = _load(); rec = devs.get(k)
    if isinstance(rec,dict) and rec.get("unique_device_id"):
        fp = _build_fp(k); merged = {**fp,**rec}
        if not merged.get("client_ip") or _is_priv(merged.get("client_ip","")):
            merged["client_ip"] = _gen_ip()
        if merged != rec: devs[k]=merged; _save(devs)
        return merged
    fp = _build_fp(k); devs[k]=fp; _save(devs); return fp

def refresh_device_ip(uid):
    k = str(uid); devs = _load(); rec = devs.get(k)
    if not isinstance(rec,dict) or not rec.get("unique_device_id"): return get_device_for_uid(k)
    rec["client_ip"] = _gen_ip(); rec["network_type"] = random.choice(_NET)
    devs[k]=rec; _save(devs); return rec

def random_device(): return _build_fp(f"random-{uuid.uuid4()}")
def list_devices(): return list(_load().values())
def device_pool_size(): return len(DEVICE_POOL)
