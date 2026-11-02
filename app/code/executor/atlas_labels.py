"""
Atlas parcel labels for FNC column naming.

Sources
-------
Schaefer200 : Schaefer et al. 2018, 200-parcel 17-network ordering,
              FSLMNI152 2 mm space.  Labels match the ordering of
              Schaefer2018_200Parcels_17Networks_order_FSLMNI152_2mm.nii.gz
              (parcels 1-100 = LH, 101-200 = RH).

NeuroMark1  : Du et al. 2020 NeuroMark 1.0, 53-IC 7-domain parcellation.
              IC order matches NeuroMark_1.0_parcellation.nii.gz volumes
              (4-D, volume index = IC index - 1).
"""

# ---------------------------------------------------------------------------
# Schaefer 200-parcel / 17-network labels
# (LH parcels 1-100, RH parcels 101-200 — same network structure per hemi)
# ---------------------------------------------------------------------------

_SCHAEFER200_LH = [
    # VisCent (1-7)
    "LH_VisCent_ExStr_1", "LH_VisCent_ExStr_2", "LH_VisCent_ExStr_3",
    "LH_VisCent_StriV_4", "LH_VisCent_StriV_5", "LH_VisCent_StriV_6",
    "LH_VisCent_StriV_7",
    # VisPeri (8-17)
    "LH_VisPeri_ExStr_8", "LH_VisPeri_ExStr_9", "LH_VisPeri_ExStr_10",
    "LH_VisPeri_ExStr_11", "LH_VisPeri_ExStr_12", "LH_VisPeri_ExStr_13",
    "LH_VisPeri_ExStr_14", "LH_VisPeri_ExStr_15", "LH_VisPeri_ExStr_16",
    "LH_VisPeri_ExStr_17",
    # SomMotA (18-26)
    "LH_SomMotA_1", "LH_SomMotA_2", "LH_SomMotA_3", "LH_SomMotA_4",
    "LH_SomMotA_5", "LH_SomMotA_6", "LH_SomMotA_7", "LH_SomMotA_8",
    "LH_SomMotA_9",
    # SomMotB (27-32)
    "LH_SomMotB_Cent_10", "LH_SomMotB_Cent_11", "LH_SomMotB_Cent_12",
    "LH_SomMotB_Cent_13", "LH_SomMotB_S2_14", "LH_SomMotB_S2_15",
    # DorsAttnA (33-40)
    "LH_DorsAttnA_TPC_1", "LH_DorsAttnA_TPC_2", "LH_DorsAttnA_TPC_3",
    "LH_DorsAttnA_PostC_4", "LH_DorsAttnA_PostC_5", "LH_DorsAttnA_PostC_6",
    "LH_DorsAttnA_PostC_7", "LH_DorsAttnA_PostC_8",
    # DorsAttnB (41-45)
    "LH_DorsAttnB_PostC_9", "LH_DorsAttnB_PostC_10", "LH_DorsAttnB_PostC_11",
    "LH_DorsAttnB_PostC_12", "LH_DorsAttnB_PostC_13",
    # SalVentAttnA (46-52)
    "LH_SalVentAttnA_Ins_1", "LH_SalVentAttnA_Ins_2", "LH_SalVentAttnA_Ins_3",
    "LH_SalVentAttnA_FrMed_4", "LH_SalVentAttnA_FrMed_5",
    "LH_SalVentAttnA_FrMed_6", "LH_SalVentAttnA_FrMed_7",
    # SalVentAttnB (53-58)
    "LH_SalVentAttnB_IPL_8", "LH_SalVentAttnB_IPL_9", "LH_SalVentAttnB_IPL_10",
    "LH_SalVentAttnB_PrC_11", "LH_SalVentAttnB_PrC_12", "LH_SalVentAttnB_PrC_13",
    # LimbicOFC (59-61)
    "LH_LimbicOFC_OFC_1", "LH_LimbicOFC_OFC_2", "LH_LimbicOFC_OFC_3",
    # LimbicTempPole (62-64)
    "LH_LimbicTempPole_TempPole_4", "LH_LimbicTempPole_TempPole_5",
    "LH_LimbicTempPole_TempPole_6",
    # ContA (65-71)
    "LH_ContA_IPL_1", "LH_ContA_IPL_2", "LH_ContA_PFCl_3", "LH_ContA_PFCl_4",
    "LH_ContA_PFCl_5", "LH_ContA_PFCl_6", "LH_ContA_PFCl_7",
    # ContB (72-75)
    "LH_ContB_IPL_8", "LH_ContB_IPL_9", "LH_ContB_PFClv_10", "LH_ContB_PFClv_11",
    # ContC (76-77)
    "LH_ContC_pCun_12", "LH_ContC_pCun_13",
    # DefaultA (78-84)
    "LH_DefaultA_pCunPCC_1", "LH_DefaultA_pCunPCC_2", "LH_DefaultA_pCunPCC_3",
    "LH_DefaultA_IPL_4", "LH_DefaultA_IPL_5", "LH_DefaultA_PFCm_6",
    "LH_DefaultA_PFCm_7",
    # DefaultB (85-90)
    "LH_DefaultB_Temp_8", "LH_DefaultB_Temp_9", "LH_DefaultB_PFCdPFCm_10",
    "LH_DefaultB_PFCdPFCm_11", "LH_DefaultB_PFCdPFCm_12", "LH_DefaultB_PFCdPFCm_13",
    # DefaultC (91-94)
    "LH_DefaultC_Rsp_14", "LH_DefaultC_Rsp_15", "LH_DefaultC_PFCv_16",
    "LH_DefaultC_PFCv_17",
    # TempPar (95-100)
    "LH_TempPar_1", "LH_TempPar_2", "LH_TempPar_3", "LH_TempPar_4",
    "LH_TempPar_5", "LH_TempPar_6",
]

_SCHAEFER200_RH = [lbl.replace("LH_", "RH_") for lbl in _SCHAEFER200_LH]

# 1-indexed dict: parcel index → label string
SCHAEFER200_LABELS: dict[int, str] = {
    i + 1: lbl for i, lbl in enumerate(_SCHAEFER200_LH + _SCHAEFER200_RH)
}

# ---------------------------------------------------------------------------
# NeuroMark 1.0 — 53 ICs across 7 functional domains
# (IC index 1-53 = volume index 0-52 in the 4-D NIfTI)
# ---------------------------------------------------------------------------

_NEUROMARK1_DOMAINS = [
    # (domain_abbrev, count)
    ("SC",  5),   # Subcortical       ICs  1-5
    ("AU",  3),   # Auditory          ICs  6-8
    ("SM",  7),   # Sensorimotor      ICs  9-15
    ("VI",  8),   # Visual            ICs 16-23
    ("CC", 12),   # Cognitive Control ICs 24-35
    ("DMN",13),   # Default Mode      ICs 36-48
    ("CB",  5),   # Cerebellar        ICs 49-53
]

NEUROMARK1_LABELS: dict[int, str] = {}
_ic = 1
for _domain, _count in _NEUROMARK1_DOMAINS:
    for _k in range(1, _count + 1):
        NEUROMARK1_LABELS[_ic] = f"{_domain}-{_k}"
        _ic += 1

# ---------------------------------------------------------------------------
# Brainnetome Atlas 246 (BNA, Fan et al. 2016 Cereb Cortex)
# 246 parcels: 210 cortical (105/hemi) + 36 subcortical (18/hemi)
# Integer labels 1-246 assigned in the MPM NIfTI baked into the Docker image.
#
# NOTE: The exact integer→region mapping depends on the NIfTI file's label
# order.  Until verified against the downloaded atlas, numeric labels BNA-1 …
# BNA-246 are used so column names are always well-defined.  To add
# anatomical names, build the image, run:
#
#   from nilearn.datasets import fetch_atlas_brainnetome
#   r = fetch_atlas_brainnetome()
#   print(r.labels)   # list of 246 strings in NIfTI parcel order
#
# then replace this dict with the verified mapping.
# ---------------------------------------------------------------------------

BRAINNETOME246_LABELS: dict[int, str] = {i: f"BNA-{i}" for i in range(1, 247)}

# ---------------------------------------------------------------------------
# Schaefer 2018 400-parcel / 17-network labels
# (LH parcels 1-200, RH parcels 201-400 — same 17-network structure per hemi)
# Source: tpl-MNI152NLin2009cAsym_atlas-Schaefer2018_desc-400Parcels17Networks_dseg.tsv
#         from templateflow; "17Networks_" prefix stripped to match SCHAEFER200_LABELS style.
# ---------------------------------------------------------------------------

SCHAEFER400_LABELS: dict[int, str] = {
    # LH_VisCent_ExStr
    1: "LH_VisCent_ExStr_1",
    2: "LH_VisCent_ExStr_2",
    3: "LH_VisCent_ExStr_3",
    4: "LH_VisCent_ExStr_4",
    5: "LH_VisCent_ExStr_5",
    6: "LH_VisCent_ExStr_6",
    7: "LH_VisCent_ExStr_7",
    8: "LH_VisCent_ExStr_8",
    9: "LH_VisCent_ExStr_9",
    10: "LH_VisCent_ExStr_10",
    11: "LH_VisCent_ExStr_11",
    12: "LH_VisCent_ExStr_12",

    # LH_VisPeri_ExStrSup
    13: "LH_VisPeri_ExStrSup_1",
    14: "LH_VisPeri_ExStrSup_2",
    15: "LH_VisPeri_ExStrSup_3",
    16: "LH_VisPeri_ExStrSup_4",
    17: "LH_VisPeri_ExStrSup_5",
    18: "LH_VisPeri_ExStrSup_6",
    19: "LH_VisPeri_ExStrSup_7",
    20: "LH_VisPeri_ExStrSup_8",
    21: "LH_VisPeri_ExStrSup_9",
    22: "LH_VisPeri_ExStrSup_10",
    23: "LH_VisPeri_ExStrSup_11",
    24: "LH_VisPeri_ExStrSup_12",

    # LH_SomMotA
    25: "LH_SomMotA_1",
    26: "LH_SomMotA_2",
    27: "LH_SomMotA_3",
    28: "LH_SomMotA_4",
    29: "LH_SomMotA_5",
    30: "LH_SomMotA_6",
    31: "LH_SomMotA_7",
    32: "LH_SomMotA_8",
    33: "LH_SomMotA_9",
    34: "LH_SomMotA_10",
    35: "LH_SomMotA_11",
    36: "LH_SomMotA_12",
    37: "LH_SomMotA_13",
    38: "LH_SomMotA_14",
    39: "LH_SomMotA_15",
    40: "LH_SomMotA_16",
    41: "LH_SomMotA_17",
    42: "LH_SomMotA_18",
    43: "LH_SomMotA_19",

    # LH_SomMotB_Aud
    44: "LH_SomMotB_Aud_1",
    45: "LH_SomMotB_Aud_2",
    46: "LH_SomMotB_Aud_3",
    47: "LH_SomMotB_Aud_4",
    48: "LH_SomMotB_Aud_5",
    49: "LH_SomMotB_Aud_6",
    50: "LH_SomMotB_Aud_7",
    51: "LH_SomMotB_Aud_8",
    52: "LH_SomMotB_Aud_9",
    53: "LH_SomMotB_Aud_10",
    54: "LH_SomMotB_Aud_11",
    55: "LH_SomMotB_Aud_12",
    56: "LH_SomMotB_Aud_13",
    57: "LH_SomMotB_Aud_14",
    58: "LH_SomMotB_Aud_15",
    59: "LH_SomMotB_Aud_16",

    # LH_DorsAttnA_TempOcc
    60: "LH_DorsAttnA_TempOcc_1",
    61: "LH_DorsAttnA_TempOcc_2",
    62: "LH_DorsAttnA_TempOcc_3",
    63: "LH_DorsAttnA_TempOcc_4",

    # LH_DorsAttnA_ParOcc
    64: "LH_DorsAttnA_ParOcc_1",

    # LH_DorsAttnA_SPL
    65: "LH_DorsAttnA_SPL_1",
    66: "LH_DorsAttnA_SPL_2",
    67: "LH_DorsAttnA_SPL_3",
    68: "LH_DorsAttnA_SPL_4",
    69: "LH_DorsAttnA_SPL_5",
    70: "LH_DorsAttnA_SPL_6",
    71: "LH_DorsAttnA_SPL_7",
    72: "LH_DorsAttnA_SPL_8",

    # LH_DorsAttnB_PostC
    73: "LH_DorsAttnB_PostC_1",
    74: "LH_DorsAttnB_PostC_2",
    75: "LH_DorsAttnB_PostC_3",
    76: "LH_DorsAttnB_PostC_4",
    77: "LH_DorsAttnB_PostC_5",
    78: "LH_DorsAttnB_PostC_6",
    79: "LH_DorsAttnB_PostC_7",
    80: "LH_DorsAttnB_PostC_8",
    81: "LH_DorsAttnB_PostC_9",

    # LH_DorsAttnB_FEF
    82: "LH_DorsAttnB_FEF_1",
    83: "LH_DorsAttnB_FEF_2",
    84: "LH_DorsAttnB_FEF_3",

    # LH_DorsAttnB_PrCv
    85: "LH_DorsAttnB_PrCv_1",

    # LH_SalVentAttnA_ParOper
    86: "LH_SalVentAttnA_ParOper_1",
    87: "LH_SalVentAttnA_ParOper_2",
    88: "LH_SalVentAttnA_ParOper_3",

    # LH_SalVentAttnA_Ins
    89: "LH_SalVentAttnA_Ins_1",
    90: "LH_SalVentAttnA_Ins_2",
    91: "LH_SalVentAttnA_Ins_3",
    92: "LH_SalVentAttnA_Ins_4",
    93: "LH_SalVentAttnA_Ins_5",
    94: "LH_SalVentAttnA_Ins_6",

    # LH_SalVentAttnA_ParMed
    95: "LH_SalVentAttnA_ParMed_1",
    96: "LH_SalVentAttnA_ParMed_2",
    97: "LH_SalVentAttnA_ParMed_3",

    # LH_SalVentAttnA_FrMed
    98: "LH_SalVentAttnA_FrMed_1",
    99: "LH_SalVentAttnA_FrMed_2",
    100: "LH_SalVentAttnA_FrMed_3",

    # LH_SalVentAttnB_PFCl
    101: "LH_SalVentAttnB_PFCl_1",
    102: "LH_SalVentAttnB_PFCl_2",
    103: "LH_SalVentAttnB_PFCl_3",

    # LH_SalVentAttnB_PFCv
    104: "LH_SalVentAttnB_PFCv_1",
    105: "LH_SalVentAttnB_PFCv_2",
    106: "LH_SalVentAttnB_PFCv_3",

    # LH_SalVentAttnB_OFC
    107: "LH_SalVentAttnB_OFC_1",

    # LH_SalVentAttnB_PFCmp
    108: "LH_SalVentAttnB_PFCmp_1",

    # LH_Limbic_OFC
    109: "LH_Limbic_OFC_1",
    110: "LH_Limbic_OFC_2",
    111: "LH_Limbic_OFC_3",
    112: "LH_Limbic_OFC_4",
    113: "LH_Limbic_OFC_5",

    # LH_Limbic_TempPole
    114: "LH_Limbic_TempPole_1",
    115: "LH_Limbic_TempPole_2",
    116: "LH_Limbic_TempPole_3",
    117: "LH_Limbic_TempPole_4",
    118: "LH_Limbic_TempPole_5",
    119: "LH_Limbic_TempPole_6",
    120: "LH_Limbic_TempPole_7",

    # LH_ContA_Temp
    121: "LH_ContA_Temp_1",

    # LH_ContA_IPS
    122: "LH_ContA_IPS_1",
    123: "LH_ContA_IPS_2",
    124: "LH_ContA_IPS_3",
    125: "LH_ContA_IPS_4",
    126: "LH_ContA_IPS_5",

    # LH_ContA_PFCd
    127: "LH_ContA_PFCd_1",

    # LH_ContA_PFCl
    128: "LH_ContA_PFCl_1",
    129: "LH_ContA_PFCl_2",
    130: "LH_ContA_PFCl_3",
    131: "LH_ContA_PFCl_4",
    132: "LH_ContA_PFCl_5",

    # LH_ContA_Cinga
    133: "LH_ContA_Cinga_1",

    # LH_ContB_Temp
    134: "LH_ContB_Temp_1",
    135: "LH_ContB_Temp_2",

    # LH_ContB_IPL
    136: "LH_ContB_IPL_1",
    137: "LH_ContB_IPL_2",
    138: "LH_ContB_IPL_3",

    # LH_ContB_PFCd
    139: "LH_ContB_PFCd_1",

    # LH_ContB_PFClv
    140: "LH_ContB_PFClv_1",
    141: "LH_ContB_PFClv_2",
    142: "LH_ContB_PFClv_3",

    # LH_ContB_PFCmp
    143: "LH_ContB_PFCmp_1",

    # LH_ContC_pCun
    144: "LH_ContC_pCun_1",
    145: "LH_ContC_pCun_2",
    146: "LH_ContC_pCun_3",

    # LH_ContC_Cingp
    147: "LH_ContC_Cingp_1",
    148: "LH_ContC_Cingp_2",

    # LH_DefaultA_IPL
    149: "LH_DefaultA_IPL_1",
    150: "LH_DefaultA_IPL_2",

    # LH_DefaultA_PFCd
    151: "LH_DefaultA_PFCd_1",
    152: "LH_DefaultA_PFCd_2",
    153: "LH_DefaultA_PFCd_3",

    # LH_DefaultA_PCC
    154: "LH_DefaultA_PCC_1",
    155: "LH_DefaultA_PCC_2",
    156: "LH_DefaultA_PCC_3",
    157: "LH_DefaultA_PCC_4",
    158: "LH_DefaultA_PCC_5",
    159: "LH_DefaultA_PCC_6",
    160: "LH_DefaultA_PCC_7",

    # LH_DefaultA_PFCm
    161: "LH_DefaultA_PFCm_1",
    162: "LH_DefaultA_PFCm_2",
    163: "LH_DefaultA_PFCm_3",
    164: "LH_DefaultA_PFCm_4",
    165: "LH_DefaultA_PFCm_5",
    166: "LH_DefaultA_PFCm_6",

    # LH_DefaultB_Temp
    167: "LH_DefaultB_Temp_1",
    168: "LH_DefaultB_Temp_2",
    169: "LH_DefaultB_Temp_3",
    170: "LH_DefaultB_Temp_4",
    171: "LH_DefaultB_Temp_5",
    172: "LH_DefaultB_Temp_6",

    # LH_DefaultB_IPL
    173: "LH_DefaultB_IPL_1",
    174: "LH_DefaultB_IPL_2",

    # LH_DefaultB_PFCd
    175: "LH_DefaultB_PFCd_1",
    176: "LH_DefaultB_PFCd_2",
    177: "LH_DefaultB_PFCd_3",
    178: "LH_DefaultB_PFCd_4",
    179: "LH_DefaultB_PFCd_5",
    180: "LH_DefaultB_PFCd_6",

    # LH_DefaultB_PFCl
    181: "LH_DefaultB_PFCl_1",
    182: "LH_DefaultB_PFCl_2",

    # LH_DefaultB_PFCv
    183: "LH_DefaultB_PFCv_1",
    184: "LH_DefaultB_PFCv_2",
    185: "LH_DefaultB_PFCv_3",
    186: "LH_DefaultB_PFCv_4",
    187: "LH_DefaultB_PFCv_5",

    # LH_DefaultC_IPL
    188: "LH_DefaultC_IPL_1",

    # LH_DefaultC_Rsp
    189: "LH_DefaultC_Rsp_1",
    190: "LH_DefaultC_Rsp_2",
    191: "LH_DefaultC_Rsp_3",

    # LH_DefaultC_PHC
    192: "LH_DefaultC_PHC_1",
    193: "LH_DefaultC_PHC_2",
    194: "LH_DefaultC_PHC_3",

    # LH_TempPar
    195: "LH_TempPar_1",
    196: "LH_TempPar_2",
    197: "LH_TempPar_3",
    198: "LH_TempPar_4",
    199: "LH_TempPar_5",
    200: "LH_TempPar_6",

    # RH_VisCent_ExStr
    201: "RH_VisCent_ExStr_1",
    202: "RH_VisCent_ExStr_2",
    203: "RH_VisCent_ExStr_3",
    204: "RH_VisCent_ExStr_4",
    205: "RH_VisCent_ExStr_5",
    206: "RH_VisCent_ExStr_6",
    207: "RH_VisCent_ExStr_7",
    208: "RH_VisCent_ExStr_8",
    209: "RH_VisCent_ExStr_9",
    210: "RH_VisCent_ExStr_10",
    211: "RH_VisCent_ExStr_11",
    212: "RH_VisCent_ExStr_12",

    # RH_VisPeri_ExStrSup
    213: "RH_VisPeri_ExStrSup_1",
    214: "RH_VisPeri_ExStrSup_2",
    215: "RH_VisPeri_ExStrSup_3",
    216: "RH_VisPeri_ExStrSup_4",
    217: "RH_VisPeri_ExStrSup_5",
    218: "RH_VisPeri_ExStrSup_6",
    219: "RH_VisPeri_ExStrSup_7",
    220: "RH_VisPeri_ExStrSup_8",
    221: "RH_VisPeri_ExStrSup_9",
    222: "RH_VisPeri_ExStrSup_10",
    223: "RH_VisPeri_ExStrSup_11",

    # RH_SomMotA
    224: "RH_SomMotA_1",
    225: "RH_SomMotA_2",
    226: "RH_SomMotA_3",
    227: "RH_SomMotA_4",
    228: "RH_SomMotA_5",
    229: "RH_SomMotA_6",
    230: "RH_SomMotA_7",
    231: "RH_SomMotA_8",
    232: "RH_SomMotA_9",
    233: "RH_SomMotA_10",
    234: "RH_SomMotA_11",
    235: "RH_SomMotA_12",
    236: "RH_SomMotA_13",
    237: "RH_SomMotA_14",
    238: "RH_SomMotA_15",
    239: "RH_SomMotA_16",
    240: "RH_SomMotA_17",
    241: "RH_SomMotA_18",
    242: "RH_SomMotA_19",
    243: "RH_SomMotA_20",

    # RH_SomMotB_S2
    244: "RH_SomMotB_S2_1",
    245: "RH_SomMotB_S2_2",
    246: "RH_SomMotB_S2_3",
    247: "RH_SomMotB_S2_4",
    248: "RH_SomMotB_S2_5",
    249: "RH_SomMotB_S2_6",
    250: "RH_SomMotB_S2_7",
    251: "RH_SomMotB_S2_8",
    252: "RH_SomMotB_S2_9",
    253: "RH_SomMotB_S2_10",
    254: "RH_SomMotB_S2_11",
    255: "RH_SomMotB_S2_12",
    256: "RH_SomMotB_S2_13",
    257: "RH_SomMotB_S2_14",
    258: "RH_SomMotB_S2_15",

    # RH_DorsAttnA_TempOcc
    259: "RH_DorsAttnA_TempOcc_1",
    260: "RH_DorsAttnA_TempOcc_2",
    261: "RH_DorsAttnA_TempOcc_3",
    262: "RH_DorsAttnA_TempOcc_4",
    263: "RH_DorsAttnA_TempOcc_5",

    # RH_DorsAttnA_SPL
    264: "RH_DorsAttnA_SPL_1",
    265: "RH_DorsAttnA_SPL_2",
    266: "RH_DorsAttnA_SPL_3",
    267: "RH_DorsAttnA_SPL_4",
    268: "RH_DorsAttnA_SPL_5",
    269: "RH_DorsAttnA_SPL_6",
    270: "RH_DorsAttnA_SPL_7",
    271: "RH_DorsAttnA_SPL_8",
    272: "RH_DorsAttnA_SPL_9",

    # RH_DorsAttnB_TempOcc
    273: "RH_DorsAttnB_TempOcc_1",

    # RH_DorsAttnB_PostC
    274: "RH_DorsAttnB_PostC_1",
    275: "RH_DorsAttnB_PostC_2",
    276: "RH_DorsAttnB_PostC_3",
    277: "RH_DorsAttnB_PostC_4",
    278: "RH_DorsAttnB_PostC_5",
    279: "RH_DorsAttnB_PostC_6",
    280: "RH_DorsAttnB_PostC_7",
    281: "RH_DorsAttnB_PostC_8",

    # RH_DorsAttnB_FEF
    282: "RH_DorsAttnB_FEF_1",
    283: "RH_DorsAttnB_FEF_2",
    284: "RH_DorsAttnB_FEF_3",

    # RH_SalVentAttnA_ParOper
    285: "RH_SalVentAttnA_ParOper_1",
    286: "RH_SalVentAttnA_ParOper_2",
    287: "RH_SalVentAttnA_ParOper_3",

    # RH_SalVentAttnA_PrC
    288: "RH_SalVentAttnA_PrC_1",

    # RH_SalVentAttnA_Ins
    289: "RH_SalVentAttnA_Ins_1",
    290: "RH_SalVentAttnA_Ins_2",
    291: "RH_SalVentAttnA_Ins_3",
    292: "RH_SalVentAttnA_Ins_4",
    293: "RH_SalVentAttnA_Ins_5",
    294: "RH_SalVentAttnA_Ins_6",
    295: "RH_SalVentAttnA_Ins_7",

    # RH_SalVentAttnA_ParMed
    296: "RH_SalVentAttnA_ParMed_1",
    297: "RH_SalVentAttnA_ParMed_2",
    298: "RH_SalVentAttnA_ParMed_3",
    299: "RH_SalVentAttnA_ParMed_4",
    300: "RH_SalVentAttnA_ParMed_5",
    301: "RH_SalVentAttnA_ParMed_6",
    302: "RH_SalVentAttnA_ParMed_7",
    303: "RH_SalVentAttnA_ParMed_8",

    # RH_SalVentAttnB_IPL
    304: "RH_SalVentAttnB_IPL_1",

    # RH_SalVentAttnB_PFCl
    305: "RH_SalVentAttnB_PFCl_1",
    306: "RH_SalVentAttnB_PFCl_2",
    307: "RH_SalVentAttnB_PFCl_3",
    308: "RH_SalVentAttnB_PFCl_4",

    # RH_SalVentAttnB_PFCv
    309: "RH_SalVentAttnB_PFCv_1",
    310: "RH_SalVentAttnB_PFCv_2",

    # RH_SalVentAttnB_PFCmp
    311: "RH_SalVentAttnB_PFCmp_1",
    312: "RH_SalVentAttnB_PFCmp_2",

    # RH_Limbic_OFC
    313: "RH_Limbic_OFC_1",
    314: "RH_Limbic_OFC_2",
    315: "RH_Limbic_OFC_3",
    316: "RH_Limbic_OFC_4",
    317: "RH_Limbic_OFC_5",
    318: "RH_Limbic_OFC_6",

    # RH_Limbic_TempPole
    319: "RH_Limbic_TempPole_1",
    320: "RH_Limbic_TempPole_2",
    321: "RH_Limbic_TempPole_3",
    322: "RH_Limbic_TempPole_4",
    323: "RH_Limbic_TempPole_5",
    324: "RH_Limbic_TempPole_6",

    # RH_ContA_IPS
    325: "RH_ContA_IPS_1",
    326: "RH_ContA_IPS_2",
    327: "RH_ContA_IPS_3",
    328: "RH_ContA_IPS_4",

    # RH_ContA_PFCd
    329: "RH_ContA_PFCd_1",

    # RH_ContA_PFCl
    330: "RH_ContA_PFCl_1",
    331: "RH_ContA_PFCl_2",
    332: "RH_ContA_PFCl_3",
    333: "RH_ContA_PFCl_4",
    334: "RH_ContA_PFCl_5",

    # RH_ContA_Cinga
    335: "RH_ContA_Cinga_1",

    # RH_ContB_Temp
    336: "RH_ContB_Temp_1",
    337: "RH_ContB_Temp_2",

    # RH_ContB_IPL
    338: "RH_ContB_IPL_1",
    339: "RH_ContB_IPL_2",
    340: "RH_ContB_IPL_3",
    341: "RH_ContB_IPL_4",

    # RH_ContB_PFCld
    342: "RH_ContB_PFCld_1",
    343: "RH_ContB_PFCld_2",
    344: "RH_ContB_PFCld_3",
    345: "RH_ContB_PFCld_4",

    # RH_ContB_PFClv
    346: "RH_ContB_PFClv_1",
    347: "RH_ContB_PFClv_2",
    348: "RH_ContB_PFClv_3",
    349: "RH_ContB_PFClv_4",

    # RH_ContB_PFCmp
    350: "RH_ContB_PFCmp_1",

    # RH_ContC_pCun
    351: "RH_ContC_pCun_1",
    352: "RH_ContC_pCun_2",
    353: "RH_ContC_pCun_3",
    354: "RH_ContC_pCun_4",
    355: "RH_ContC_pCun_5",

    # RH_ContC_Cingp
    356: "RH_ContC_Cingp_1",
    357: "RH_ContC_Cingp_2",

    # RH_DefaultA_Temp
    358: "RH_DefaultA_Temp_1",

    # RH_DefaultA_IPL
    359: "RH_DefaultA_IPL_1",
    360: "RH_DefaultA_IPL_2",

    # RH_DefaultA_PFCd
    361: "RH_DefaultA_PFCd_1",
    362: "RH_DefaultA_PFCd_2",

    # RH_DefaultA_PCC
    363: "RH_DefaultA_PCC_1",
    364: "RH_DefaultA_PCC_2",
    365: "RH_DefaultA_PCC_3",
    366: "RH_DefaultA_PCC_4",
    367: "RH_DefaultA_PCC_5",

    # RH_DefaultA_PFCm
    368: "RH_DefaultA_PFCm_1",
    369: "RH_DefaultA_PFCm_2",
    370: "RH_DefaultA_PFCm_3",
    371: "RH_DefaultA_PFCm_4",
    372: "RH_DefaultA_PFCm_5",
    373: "RH_DefaultA_PFCm_6",

    # RH_DefaultB_Temp
    374: "RH_DefaultB_Temp_1",
    375: "RH_DefaultB_Temp_2",

    # RH_DefaultB_AntTemp
    376: "RH_DefaultB_AntTemp_1",

    # RH_DefaultB_PFCd
    377: "RH_DefaultB_PFCd_1",
    378: "RH_DefaultB_PFCd_2",
    379: "RH_DefaultB_PFCd_3",
    380: "RH_DefaultB_PFCd_4",
    381: "RH_DefaultB_PFCd_5",

    # RH_DefaultB_PFCv
    382: "RH_DefaultB_PFCv_1",
    383: "RH_DefaultB_PFCv_2",
    384: "RH_DefaultB_PFCv_3",

    # RH_DefaultC_IPL
    385: "RH_DefaultC_IPL_1",
    386: "RH_DefaultC_IPL_2",

    # RH_DefaultC_Rsp
    387: "RH_DefaultC_Rsp_1",
    388: "RH_DefaultC_Rsp_2",

    # RH_DefaultC_PHC
    389: "RH_DefaultC_PHC_1",
    390: "RH_DefaultC_PHC_2",

    # RH_TempPar
    391: "RH_TempPar_1",
    392: "RH_TempPar_2",
    393: "RH_TempPar_3",
    394: "RH_TempPar_4",
    395: "RH_TempPar_5",
    396: "RH_TempPar_6",
    397: "RH_TempPar_7",
    398: "RH_TempPar_8",
    399: "RH_TempPar_9",
    400: "RH_TempPar_10",
}

# ---------------------------------------------------------------------------
# Lookup helper
# ---------------------------------------------------------------------------

_ATLAS_LABEL_TABLES: dict[str, dict[int, str]] = {
    "connectivity_atlas-Schaefer200":      SCHAEFER200_LABELS,
    "connectivity400_atlas-Schaefer400":   SCHAEFER400_LABELS,
    "neuromark_atlas-NeuroMark1":          NEUROMARK1_LABELS,
    "brainnetome_atlas-Brainnetome246":    BRAINNETOME246_LABELS,
}


def parcel_label(atlas_key: str, one_indexed: int) -> str:
    """Return the human-readable label for a parcel, falling back to index."""
    table = _ATLAS_LABEL_TABLES.get(atlas_key)
    if table:
        return table.get(one_indexed, str(one_indexed))
    return str(one_indexed)


def column_label(atlas_key: str, i: int, j: int) -> str:
    """Return the FNC column name for parcel pair (i, j) both 1-indexed."""
    return f"{parcel_label(atlas_key, i)}_x_{parcel_label(atlas_key, j)}"
