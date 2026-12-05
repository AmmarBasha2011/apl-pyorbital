"""مولّد تلقائياً — مكتبة pyorbital لـ APL.

مكتبة pyorbital للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyorbital، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYORBITAL_FUNCS = {
    "بيوربيتال_استرونومي_جديس": "pyorbital.astronomy.jdays",
    "بيوربيتال_استرونومي_جديس_2000": "pyorbital.astronomy.jdays2000",
    "بيوربيتال_استرونومي_جلب_الت_از": "pyorbital.astronomy.get_alt_az",
    "بيوربيتال_استرونومي_جمست": "pyorbital.astronomy.gmst",
    "بيوربيتال_استرونومي_سون_ازيموث_انجل": "pyorbital.astronomy.sun_azimuth_angle",
    "بيوربيتال_استرونومي_سون_را_ديك": "pyorbital.astronomy.sun_ra_dec",
    "بيوربيتال_استرونومي_سون_زينيث_انجل": "pyorbital.astronomy.sun_zenith_angle",
    "بيوربيتال_استرونومي_سون_يرث_ديستانك_كوريكتيون": "pyorbital.astronomy.sun_earth_distance_correction",
    "بيوربيتال_استرونومي_سون_يكليبتيك_لونجيتود": "pyorbital.astronomy.sun_ecliptic_longitude",
    "بيوربيتال_استرونومي_كوس_زين": "pyorbital.astronomy.cos_zen",
    "بيوربيتال_استرونومي_وبسيرفير_بوسيتيون": "pyorbital.astronomy.observer_position",
    "بيوربيتال_تليفيل_SQ_ليت_TLE": "pyorbital.tlefile.SQLiteTLE",
    "بيوربيتال_تليفيل_SQ_ليت_TLE_أغلق": "pyorbital.tlefile.SQLiteTLE.close",
    "بيوربيتال_تليفيل_SQ_ليت_TLE_اكتب_تل_تكست": "pyorbital.tlefile.SQLiteTLE.write_tle_txt",
    "بيوربيتال_تليفيل_SQ_ليت_TLE_حدّث_دب": "pyorbital.tlefile.SQLiteTLE.update_db",
    "بيوربيتال_تليفيل_اقرأ": "pyorbital.tlefile.read",
    "بيوربيتال_تليفيل_اقرأ_بلاتفورم_أرقام": "pyorbital.tlefile.read_platform_numbers",
    "بيوربيتال_تليفيل_اقرأ_تل_فروم_مام_كسمل_ملف": "pyorbital.tlefile.read_tle_from_mmam_xml_file",
    "بيوربيتال_تليفيل_اقرأ_تليس_فروم_مام_كسمل_فيليس": "pyorbital.tlefile.read_tles_from_mmam_xml_files",
    "بيوربيتال_تليفيل_تابل_يكسيستس": "pyorbital.tlefile.table_exists",
    "بيوربيتال_تليفيل_تشيك_هل_بلاتفورم_سوبورتيد": "pyorbital.tlefile.check_is_platform_supported",
    "بيوربيتال_تليفيل_تشيكسوم_خطأ": "pyorbital.tlefile.ChecksumError",
    "بيوربيتال_تليفيل_تل": "pyorbital.tlefile.Tle",
    "بيوربيتال_تليفيل_تل_إلى_قاموس": "pyorbital.tlefile.Tle.to_dict",
    "بيوربيتال_تليفيل_جلب_بلاتفورمس_فيليباث": "pyorbital.tlefile.get_platforms_filepath",
    "بيوربيتال_تليفيل_دونلودير": "pyorbital.tlefile.Downloader",
    "بيوربيتال_تليفيل_دونلودير_اقرأ_تل_فيليس": "pyorbital.tlefile.Downloader.read_tle_files",
    "بيوربيتال_تليفيل_دونلودير_اقرأ_كسمل_ادمين_ميساجيس": "pyorbital.tlefile.Downloader.read_xml_admin_messages",
    "بيوربيتال_تليفيل_دونلودير_فيتش_بلين_تل": "pyorbital.tlefile.Downloader.fetch_plain_tle",
    "بيوربيتال_تليفيل_دونلودير_فيتش_سباسيتراك": "pyorbital.tlefile.Downloader.fetch_spacetrack",
    "بيوربيتال_تليفيل_فيتش": "pyorbital.tlefile.fetch",
    "بيوربيتال_تليفيل_كوليكت_فيليناميس": "pyorbital.tlefile.collect_filenames",
    "بيوربيتال_تليفيل_مين": "pyorbital.tlefile.main",
    "بيوربيتال_جيولوك_افهر_كومبوت_افهر_جكبس_لونلاتالت": "pyorbital.geoloc_avhrr.compute_avhrr_gcps_lonlatalt",
    "بيوربيتال_جيولوك_افهر_كومبوت_جكب_اكومولاتيد_سكواريد_ديستانسيس_إلى_ريفيرينك_لونلاتس": "pyorbital.geoloc_avhrr.compute_gcp_accumulated_squared_distances_to_reference_lonlats",
    "بيوربيتال_جيولوك_افهر_كومبوت_جكب_ديستانسيس_إلى_ريفيرينك_لونلاتس": "pyorbital.geoloc_avhrr.compute_gcp_distances_to_reference_lonlats",
    "بيوربيتال_جيولوك_افهر_يستيمات_وقت_اند_اتيتود_ديفياتيونس": "pyorbital.geoloc_avhrr.estimate_time_and_attitude_deviations",
    "بيوربيتال_جيولوك_افهر_يستيمات_وقت_وفسيت": "pyorbital.geoloc_avhrr.estimate_time_offset",
    "بيوربيتال_جيولوك_باوندينج_بوكس": "pyorbital.geoloc.bounding_box",
    "بيوربيتال_جيولوك_جلب_سينسور_انجليس": "pyorbital.geoloc.get_sensor_angles",
    "بيوربيتال_جيولوك_جلب_لونلاتالت": "pyorbital.geoloc.get_lonlatalt",
    "بيوربيتال_جيولوك_جيوديتيك_لات": "pyorbital.geoloc.geodetic_lat",
    "بيوربيتال_جيولوك_جيولوكات": "pyorbital.geoloc.geolocate",
    "بيوربيتال_جيولوك_سكان_جيوميتري": "pyorbital.geoloc.ScanGeometry",
    "بيوربيتال_جيولوك_سكان_جيوميتري_تيميس": "pyorbital.geoloc.ScanGeometry.times",
    "بيوربيتال_جيولوك_سكان_جيوميتري_فيكتورس": "pyorbital.geoloc.ScanGeometry.vectors",
    "بيوربيتال_جيولوك_سوبوينت": "pyorbital.geoloc.subpoint",
    "بيوربيتال_جيولوك_فنورم": "pyorbital.geoloc.vnorm",
    "بيوربيتال_جيولوك_قروتات": "pyorbital.geoloc.qrotate",
    "بيوربيتال_جيولوك_كواتيرنيون": "pyorbital.geoloc.Quaternion",
    "بيوربيتال_جيولوك_كواتيرنيون_روتاتيون_ماتريكس": "pyorbital.geoloc.Quaternion.rotation_matrix",
    "بيوربيتال_جيولوك_كومبوت_بيكسيلس": "pyorbital.geoloc.compute_pixels",
    "بيوربيتال_جيولوك_كومبوت_ياو_ستيرينج": "pyorbital.geoloc.compute_yaw_steering",
    "بيوربيتال_جيولوك_منورم": "pyorbital.geoloc.mnorm",
    "بيوربيتال_جيولوك_نورم": "pyorbital.geoloc.norm",
    "بيوربيتال_جيولوك_هنورم": "pyorbital.geoloc.hnorm",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_اتمس": "pyorbital.geoloc_instrument_definitions.atms",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_اسكات": "pyorbital.geoloc_instrument_definitions.ascat",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر": "pyorbital.geoloc_instrument_definitions.avhrr",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_40_جيوم": "pyorbital.geoloc_instrument_definitions.avhrr_40_geom",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_جاك": "pyorbital.geoloc_instrument_definitions.avhrr_gac",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_جاك_فروم_تيميس": "pyorbital.geoloc_instrument_definitions.avhrr_gac_from_times",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_فروم_تيميس": "pyorbital.geoloc_instrument_definitions.avhrr_from_times",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_كل_جيوم": "pyorbital.geoloc_instrument_definitions.avhrr_all_geom",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_يدج_جيوم": "pyorbital.geoloc_instrument_definitions.avhrr_edge_geom",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_امسوا": "pyorbital.geoloc_instrument_definitions.amsua",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_بوشبروم_سواث": "pyorbital.geoloc_instrument_definitions.PushbroomSwath",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_بوشبروم_سواث_سكان_جيوميتري": "pyorbital.geoloc_instrument_definitions.PushbroomSwath.scan_geometry",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_سلستر_نادير": "pyorbital.geoloc_instrument_definitions.slstr_nadir",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_سينجل_سطر_بوشبروم_سكان": "pyorbital.geoloc_instrument_definitions.SingleLinePushbroomScan",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_سينجل_سطر_بوشبروم_سكان_انجليس": "pyorbital.geoloc_instrument_definitions.SingleLinePushbroomScan.angles",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فوكال_بلان_وهيسكبروم_سكان": "pyorbital.geoloc_instrument_definitions.FocalPlaneWhiskbroomScan",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فوكال_بلان_وهيسكبروم_سكان_الونج_تراك_انجليس": "pyorbital.geoloc_instrument_definitions.FocalPlaneWhiskbroomScan.along_track_angles",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فوكال_بلان_وهيسكبروم_سكان_سكان_جيوميتري": "pyorbital.geoloc_instrument_definitions.FocalPlaneWhiskbroomScan.scan_geometry",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فوكال_بلان_وهيسكبروم_سكان_كروس_تراك_انجليس": "pyorbital.geoloc_instrument_definitions.FocalPlaneWhiskbroomScan.cross_track_angles",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فيرس": "pyorbital.geoloc_instrument_definitions.viirs",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فيرس_يدج_جيوم": "pyorbital.geoloc_instrument_definitions.viirs_edge_geom",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مهس": "pyorbital.geoloc_instrument_definitions.mhs",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مولتي_سطر_وهيسكبروم_سكان": "pyorbital.geoloc_instrument_definitions.MultiLineWhiskbroomScan",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مولتي_سطر_وهيسكبروم_سكان_الونج_تراك_انجليس": "pyorbital.geoloc_instrument_definitions.MultiLineWhiskbroomScan.along_track_angles",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مولتي_سطر_وهيسكبروم_سكان_سكان_جيوميتري": "pyorbital.geoloc_instrument_definitions.MultiLineWhiskbroomScan.scan_geometry",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مولتي_سطر_وهيسكبروم_سكان_كروس_تراك_انجليس": "pyorbital.geoloc_instrument_definitions.MultiLineWhiskbroomScan.cross_track_angles",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_موهس_2": "pyorbital.geoloc_instrument_definitions.mwhs2",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_هيرس_4": "pyorbital.geoloc_instrument_definitions.hirs4",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_ولسي": "pyorbital.geoloc_instrument_definitions.olci",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_وهيسكبروم_سكان": "pyorbital.geoloc_instrument_definitions.WhiskbroomScan",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_وهيسكبروم_سكان_انجليس": "pyorbital.geoloc_instrument_definitions.WhiskbroomScan.angles",
    "بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_وهيسكبروم_سكان_سكان_جيوميتري": "pyorbital.geoloc_instrument_definitions.WhiskbroomScan.scan_geometry",
    "بيوربيتال_دت_2_نب": "pyorbital.dt2np",
    "بيوربيتال_فيتش_تليس_اقرأ_إعداد": "pyorbital.fetch_tles.read_config",
    "بيوربيتال_فيتش_تليس_شغّل": "pyorbital.fetch_tles.run",
    "بيوربيتال_لوجير_تسجيل_عند": "pyorbital.logger.logging_on",
    "بيوربيتال_لوجير_تسجيل_وف": "pyorbital.logger.logging_off",
    "بيوربيتال_لوجير_جلب_لوجير": "pyorbital.logger.get_logger",
    "بيوربيتال_لوجير_ديبوج_عند": "pyorbital.logger.debug_on",
    "بيوربيتال_لوجير_نول_هاندلير": "pyorbital.logger.NullHandler",
    "بيوربيتال_لوجير_نول_هاندلير_يميت": "pyorbital.logger.NullHandler.emit",
    "بيوربيتال_وربيتال_جلب_وبسيرفير_لوك": "pyorbital.orbital.get_observer_look",
    "بيوربيتال_وربيتال_كيب_2_كسيز": "pyorbital.orbital.kep2xyz",
    "بيوربيتال_وربيتال_وربيت_يليمينتس": "pyorbital.orbital.OrbitElements",
    "بيوربيتال_وربيتال_وربيت_يليمينتس_بوسيتيون_فيكتور_ين_وربيتال_بلان": "pyorbital.orbital.OrbitElements.position_vector_in_orbital_plane",
    "بيوربيتال_وربيتال_وربيت_يليمينتس_فيلوسيتي_عند_ابوجي": "pyorbital.orbital.OrbitElements.velocity_at_apogee",
    "بيوربيتال_وربيتال_وربيت_يليمينتس_فيلوسيتي_عند_بيريجي": "pyorbital.orbital.OrbitElements.velocity_at_perigee",
    "بيوربيتال_وربيتال_وربيتال": "pyorbital.orbital.Orbital",
    "بيوربيتال_وربيتال_وربيتال_جد_اوس": "pyorbital.orbital.Orbital.find_aos",
    "بيوربيتال_وربيتال_وربيتال_جد_اول": "pyorbital.orbital.Orbital.find_aol",
    "بيوربيتال_وربيتال_وربيتال_جلب_آخر_ان_وقت": "pyorbital.orbital.Orbital.get_last_an_time",
    "بيوربيتال_وربيتال_وربيتال_جلب_التالي_باسيس": "pyorbital.orbital.Orbital.get_next_passes",
    "بيوربيتال_وربيتال_وربيتال_جلب_بوسيتيون": "pyorbital.orbital.Orbital.get_position",
    "بيوربيتال_وربيتال_وربيتال_جلب_لونلاتالت": "pyorbital.orbital.Orbital.get_lonlatalt",
    "بيوربيتال_وربيتال_وربيتال_جلب_وبسيرفير_لوك": "pyorbital.orbital.Orbital.get_observer_look",
    "بيوربيتال_وربيتال_وربيتال_جلب_وربيت_رقم": "pyorbital.orbital.Orbital.get_orbit_number",
    "بيوربيتال_وربيتال_وربيتال_جلب_يكواتوريال_كروسينج_وقت": "pyorbital.orbital.Orbital.get_equatorial_crossing_time",
    "بيوربيتال_وربيتال_وربيتال_خطأ": "pyorbital.orbital.OrbitalError",
    "بيوربيتال_وربيتال_وربيتال_وتك_2_لوكال": "pyorbital.orbital.Orbital.utc2local",
}

PYORBITAL_CONSTS = {
    "بيوربيتال_استرونومي_A": "pyorbital.astronomy.A",
    "بيوربيتال_استرونومي_F": "pyorbital.astronomy.F",
    "بيوربيتال_استرونومي_مفاكتور": "pyorbital.astronomy.MFACTOR",
    "بيوربيتال_تليفيل_ISO_TIME_فورمات": "pyorbital.tlefile.ISO_TIME_FORMAT",
    "بيوربيتال_تليفيل_PKG_إعداد_DIR": "pyorbital.tlefile.PKG_CONFIG_DIR",
    "بيوربيتال_تليفيل_SATID_TABLE": "pyorbital.tlefile.SATID_TABLE",
    "بيوربيتال_تليفيل_SATID_قيم": "pyorbital.tlefile.SATID_VALUES",
    "بيوربيتال_تليفيل_بلاتفورم_NAMES_TABLE": "pyorbital.tlefile.PLATFORM_NAMES_TABLE",
    "بيوربيتال_تليفيل_بلاتفورم_قيم": "pyorbital.tlefile.PLATFORM_VALUES",
    "بيوربيتال_جيولوك_A": "pyorbital.geoloc.A",
    "بيوربيتال_جيولوك_B": "pyorbital.geoloc.B",
    "بيوربيتال_جيولوك_OMEGA_EARTH": "pyorbital.geoloc.OMEGA_EARTH",
    "بيوربيتال_وربيتال_A": "pyorbital.orbital.A",
    "بيوربيتال_وربيتال_AE": "pyorbital.orbital.AE",
    "بيوربيتال_وربيتال_CK2": "pyorbital.orbital.CK2",
    "بيوربيتال_وربيتال_CK4": "pyorbital.orbital.CK4",
    "بيوربيتال_وربيتال_E6A": "pyorbital.orbital.E6A",
    "بيوربيتال_وربيتال_ECC_ALL": "pyorbital.orbital.ECC_ALL",
    "بيوربيتال_وربيتال_ECC_EPS": "pyorbital.orbital.ECC_EPS",
    "بيوربيتال_وربيتال_ECC_LIMIT_HIGH": "pyorbital.orbital.ECC_LIMIT_HIGH",
    "بيوربيتال_وربيتال_ECC_LIMIT_LOW": "pyorbital.orbital.ECC_LIMIT_LOW",
    "بيوربيتال_وربيتال_EPS_COS": "pyorbital.orbital.EPS_COS",
    "بيوربيتال_وربيتال_F": "pyorbital.orbital.F",
    "بيوربيتال_وربيتال_KS": "pyorbital.orbital.KS",
    "بيوربيتال_وربيتال_NR_EPS": "pyorbital.orbital.NR_EPS",
    "بيوربيتال_وربيتال_S": "pyorbital.orbital.S",
    "بيوربيتال_وربيتال_S0": "pyorbital.orbital.S0",
    "بيوربيتال_وربيتال_SGDP4_DEEP_NORM": "pyorbital.orbital.SGDP4_DEEP_NORM",
    "بيوربيتال_وربيتال_SGDP4_NEAR_NORM": "pyorbital.orbital.SGDP4_NEAR_NORM",
    "بيوربيتال_وربيتال_SGDP4_NEAR_SIMP": "pyorbital.orbital.SGDP4_NEAR_SIMP",
    "بيوربيتال_وربيتال_SGDP4_ZERO_ECC": "pyorbital.orbital.SGDP4_ZERO_ECC",
    "بيوربيتال_وربيتال_XJ3": "pyorbital.orbital.XJ3",
    "بيوربيتال_وربيتال_XKE": "pyorbital.orbital.XKE",
    "بيوربيتال_وربيتال_ا3وفك2": "pyorbital.orbital.A3OVK2",
    "بيوربيتال_وربيتال_سيكدي": "pyorbital.orbital.SECDAY",
    "بيوربيتال_وربيتال_قومس2ت": "pyorbital.orbital.QOMS2T",
    "بيوربيتال_وربيتال_كسكمبير": "pyorbital.orbital.XKMPER",
    "بيوربيتال_وربيتال_كسمنبدا": "pyorbital.orbital.XMNPDA",
}

IMPORT_MODULES = ['pyorbital', 'pyorbital.astronomy', 'pyorbital.fetch_tles', 'pyorbital.geoloc', 'pyorbital.geoloc_avhrr', 'pyorbital.geoloc_instrument_definitions', 'pyorbital.logger', 'pyorbital.orbital', 'pyorbital.tlefile']
IMPORT_CHECK = r"(?<![\w.])(?:pyorbital)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYORBITAL_HELP = [
    "# pyorbital - مكتبة pyorbital للغة APL",
]

_PYORBITAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyorbital_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYORBITAL_CONSTS:
        return PYORBITAL_CONSTS[word]
    if word in PYORBITAL_FUNCS:
        return PYORBITAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYORBITAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYORBITAL_TOKEN.sub(_pyorbital_replace, text)
