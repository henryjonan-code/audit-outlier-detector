"""
HSC Blacklist - Saham High Shareholding Concentration
=====================================================
Saham yang DIKELUARKAN BEI dari perhitungan IHSG (dan IDX30, LQ45, IDX80).

Dasar: Pengumuman BEI Peng-00201/BEI.POP/10-2026 (21 Okt 2026)
Efektif: 2 November 2026
Status: BUKAN delisting - saham tetap bisa diperdagangkan,
        tapi pergerakan harganya tidak lagi dihitung di indeks utama.

ALASAN: Free float terlalu kecil / kepemilikan terkonsentrasi (HSC).
        Rawan dimanipulasi. Secara prinsip Buffett = governance/likuiditas
        buruk, jadi WAJIB dikeluarkan dari radar screener kita.

CARA UPDATE:
  - Daftar ini DINAMIS. BEI bisa menamb/mengurangi tiap evaluasi.
  - Jadwal evaluasi: Jan, Apr, Jul, Okt (efektif hari bursa pertama
    Feb, Mei, Agu, Nov). Perubahan di luar jadwal juga langsung berlaku.
  - Kalau ada pengumuman baru, tambahkan/hapus ticker di set di bawah
    dan update LAST_UPDATED + jumlahnya.

Sumber verifikasi: idx.co.id (pengumuman resmi), detikFinance, Kontan, Bisnis.
"""

LAST_UPDATED = "7 Desember 2026"
EFFECTIVE_DATE = "7 Desember 2026"
ANNOUNCEMENT = "BEI/KSEI 3 Des 2026 (posisi 30 Nov 2026)"

# =============================================================================
# DAFTAR HITAM HSC - daftar resmi lengkap 386 saham
# Sumber: pengumuman BEI/KSEI 3 Des 2026, posisi kepemilikan 30 Nov 2026
# Kriteria BEI: maks. 10 pemegang saham menguasai >= 92,5% saham.
# Keluar dari daftar jika konsentrasi turun < 90%.
# =============================================================================
HSC_BLACKLIST = {
    "ABDA", "ACST", "ADCP", "ADES", "ADMF", "ADMG", "AGAR", "AGII", "AGRS", "AKPI",
    "AKSI", "ALII", "ALKA", "ALMI", "AMAG", "AMAN", "AMAR", "AMFG", "AMOR", "ANJT",
    "APII", "APLI", "AREA", "ARGO", "ARTA", "ASBI", "ASDM", "ASRM", "AUTO", "AWAN",
    "AXIO", "BABY", "BAJA", "BALI", "BATA", "BATR", "BBHI", "BBLD", "BBMD", "BBRM",
    "BBSI", "BBSS", "BCIC", "BDKR", "BDMN", "BELI", "BESS", "BIKA", "BIKE", "BIMA",
    "BINA", "BINO", "BKDP", "BKSW", "BLES", "BLOG", "BLTZ", "BLUE", "BMAS", "BNBA",
    "BNGA", "BNII", "BNLI", "BOAT", "BOBA", "BOLT", "BPFI", "BPII", "BPTR", "BRAM",
    "BREN", "BRIS", "BRNA", "BSSR", "BSWD", "BTON", "BTPN", "BUAH", "BUDI", "BUKK",
    "BYAN", "CAKK", "CAMP", "CANI", "CASH", "CASS", "CBPE", "CBUT", "CCSI", "CDIA",
    "CEKA", "CENT", "CITA", "CITY", "CLAY", "CLEO", "CMNP", "CMNT", "CMPP", "CNMA",
    "CRAB", "CRSN", "CSAP", "CSRA", "CTBN", "DAAZ", "DART", "DAYA", "DCII", "DEPO",
    "DGIK", "DGWG", "DLTA", "DMND", "DNAR", "DNET", "DSSA", "DUTI", "DVLA", "DWGL",
    "ECII", "EDGE", "EKAD", "ELPI", "EMDE", "ENAK", "EPMT", "ERTX", "ESTA", "ESTI",
    "ETWA", "FAPA", "FAST", "FASW", "FILM", "FISH", "FITT", "FMII", "FOOD", "FORE",
    "FORU", "FPNI", "GDST", "GDYR", "GEMS", "GGRP", "GHON", "GIAA", "GLOB", "GMFI",
    "GMTD", "GOLD", "GOLF", "GRIA", "GSMF", "GTBO", "GTRA", "GUNA", "GWSA", "HALO",
    "HATM", "HDFA", "HERO", "HITS", "HMSP", "HOMI", "HOTL", "HYGN", "IBST", "IDPR",
    "IFII", "IFSH", "IGAR", "IKBI", "IKPM", "IMAS", "IMJS", "INAF", "INDO", "INDR",
    "INDS", "INPP", "INRU", "INTD", "IPAC", "IPCM", "IPOL", "JARR", "JAWA", "JECC",
    "JRPT", "JSPT", "KAEF", "KBLM", "KDSI", "KEJU", "KIAS", "KING", "KINO", "KLIN",
    "KMTR", "KOBX", "KOIN", "KONI", "KOPI", "KSIX", "LFLO", "LIFE", "LINK", "LION",
    "LMPI", "LPCK", "LPGI", "LRNA", "MAPB", "MAPI", "MASB", "MAYA", "MBAP", "MBSS",
    "MCOL", "MCOR", "MDIA", "MDKI", "MDLA", "MEGA", "MERK", "META", "MFMI", "MGNA",
    "MGRO", "MINE", "MKAP", "MKNT", "MKPI", "MKTR", "MLBI", "MLIA", "MLPT", "MMLP",
    "MOLI", "MORA", "MPRO", "MPXL", "MSJA", "MSTI", "MTEL", "MTMH", "MTSM", "MTWI",
    "MYOH", "MYTX", "NCKL", "NELY", "NEST", "NETV", "NICE", "NICK", "NISP", "NOBU",
    "NSSS", "NZIA", "OCAP", "OMED", "OMRE", "PALM", "PANI", "PANR", "PBID", "PBSA",
    "PDES", "PDPP", "PEVE", "PGEO", "PGUN", "PJAA", "PLIN", "PMJS", "PMUI", "PNBS",
    "PNGO", "PNSE", "POLI", "POLL", "POLU", "PORT", "PRAY", "PSAB", "PSAT", "PSDN",
    "PSGO", "PSSI", "PTIS", "PTMR", "PTPW", "PTSN", "RAAM", "RANC", "RDTX", "RELI",
    "RISE", "RLCO", "ROCK", "RODA", "RONY", "ROTI", "RSCH", "RSGK", "SAFE", "SAME",
    "SAMF", "SAPX", "SATU", "SCCO", "SCNP", "SCPI", "SDPC", "SDRA", "SGRO", "SHID",
    "SHIP", "SILO", "SIPD", "SKBM", "SKLT", "SKRN", "SMAR", "SMCB", "SMDM", "SMIL",
    "SMKL", "SMMT", "SOHO", "SONA", "SOSS", "SOTS", "SRAJ", "SRTG", "SSMS", "SSTM",
    "STAA", "STTP", "SUNI", "SUPA", "SUPR", "SURE", "SWID", "TALF", "TAMU", "TBIG",
    "TBMS", "TCID", "TCPI", "TFCO", "TGKA", "TIFA", "TIRA", "TKIM", "TLDN", "TMAS",
    "TOTO", "TRGU", "TRIO", "TRIS", "TRJA", "TRUS", "TSPC", "TYRE", "UANG", "UFOE",
    "URBN", "VAST", "VERN", "VICI", "VINS", "VOKS", "VRNA", "WBSA", "WICO", "WIKA",
    "WOMF", "YPAS", "YUPI", "ZBRA", "ZONE", "ZYRX",
}


def normalize(ticker: str) -> str:
    """Buang suffix .JK dan rapikan jadi uppercase."""
    return str(ticker).replace(".JK", "").strip().upper()


def is_hsc(ticker: str) -> bool:
    """True jika saham masuk daftar hitam HSC (harus dikeluarkan dari radar)."""
    return normalize(ticker) in HSC_BLACKLIST


if __name__ == "__main__":
    print(f"HSC Blacklist - update {LAST_UPDATED}")
    print(f"Efektif {EFFECTIVE_DATE} | {ANNOUNCEMENT}")
    print(f"Total: {len(HSC_BLACKLIST)} emiten")
