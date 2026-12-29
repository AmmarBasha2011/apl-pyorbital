Last updated: 2026-12-05

# مكتبة pyorbital للغة APL

مكتبة pyorbital للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyorbital`.

## التثبيت

```
عمار مكتبة تحميل pyorbital
```

أو من داخل مشروعك:

```apl
استورد pyorbital
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyorbital`، فلازم تكون متسطبة:

```
pip install pyorbital
```

## الكلمات اللي بتضيفها

**153 عنصراً عربياً** (الدوال: 115، الثوابت: 38).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوربيتال_استرونومي_جديس` | `pyorbital.astronomy.jdays` | دالة |
| `بيوربيتال_استرونومي_جديس_2000` | `pyorbital.astronomy.jdays2000` | دالة |
| `بيوربيتال_استرونومي_جلب_الت_از` | `pyorbital.astronomy.get_alt_az` | دالة |
| `بيوربيتال_استرونومي_جمست` | `pyorbital.astronomy.gmst` | دالة |
| `بيوربيتال_استرونومي_سون_ازيموث_انجل` | `pyorbital.astronomy.sun_azimuth_angle` | دالة |
| `بيوربيتال_استرونومي_سون_را_ديك` | `pyorbital.astronomy.sun_ra_dec` | دالة |
| `بيوربيتال_استرونومي_سون_زينيث_انجل` | `pyorbital.astronomy.sun_zenith_angle` | دالة |
| `بيوربيتال_استرونومي_سون_يرث_ديستانك_كوريكتيون` | `pyorbital.astronomy.sun_earth_distance_correction` | دالة |
| `بيوربيتال_استرونومي_سون_يكليبتيك_لونجيتود` | `pyorbital.astronomy.sun_ecliptic_longitude` | دالة |
| `بيوربيتال_استرونومي_كوس_زين` | `pyorbital.astronomy.cos_zen` | دالة |
| `بيوربيتال_استرونومي_وبسيرفير_بوسيتيون` | `pyorbital.astronomy.observer_position` | دالة |
| `بيوربيتال_تليفيل_SQ_ليت_TLE` | `pyorbital.tlefile.SQLiteTLE` | دالة |
| `بيوربيتال_تليفيل_SQ_ليت_TLE_أغلق` | `pyorbital.tlefile.SQLiteTLE.close` | دالة |
| `بيوربيتال_تليفيل_SQ_ليت_TLE_اكتب_تل_تكست` | `pyorbital.tlefile.SQLiteTLE.write_tle_txt` | دالة |
| `بيوربيتال_تليفيل_SQ_ليت_TLE_حدّث_دب` | `pyorbital.tlefile.SQLiteTLE.update_db` | دالة |
| `بيوربيتال_تليفيل_اقرأ` | `pyorbital.tlefile.read` | دالة |
| `بيوربيتال_تليفيل_اقرأ_بلاتفورم_أرقام` | `pyorbital.tlefile.read_platform_numbers` | دالة |
| `بيوربيتال_تليفيل_اقرأ_تل_فروم_مام_كسمل_ملف` | `pyorbital.tlefile.read_tle_from_mmam_xml_file` | دالة |
| `بيوربيتال_تليفيل_اقرأ_تليس_فروم_مام_كسمل_فيليس` | `pyorbital.tlefile.read_tles_from_mmam_xml_files` | دالة |
| `بيوربيتال_تليفيل_تابل_يكسيستس` | `pyorbital.tlefile.table_exists` | دالة |
| `بيوربيتال_تليفيل_تشيك_هل_بلاتفورم_سوبورتيد` | `pyorbital.tlefile.check_is_platform_supported` | دالة |
| `بيوربيتال_تليفيل_تشيكسوم_خطأ` | `pyorbital.tlefile.ChecksumError` | دالة |
| `بيوربيتال_تليفيل_تل` | `pyorbital.tlefile.Tle` | دالة |
| `بيوربيتال_تليفيل_تل_إلى_قاموس` | `pyorbital.tlefile.Tle.to_dict` | دالة |
| `بيوربيتال_تليفيل_جلب_بلاتفورمس_فيليباث` | `pyorbital.tlefile.get_platforms_filepath` | دالة |
| `بيوربيتال_تليفيل_دونلودير` | `pyorbital.tlefile.Downloader` | دالة |
| `بيوربيتال_تليفيل_دونلودير_اقرأ_تل_فيليس` | `pyorbital.tlefile.Downloader.read_tle_files` | دالة |
| `بيوربيتال_تليفيل_دونلودير_اقرأ_كسمل_ادمين_ميساجيس` | `pyorbital.tlefile.Downloader.read_xml_admin_messages` | دالة |
| `بيوربيتال_تليفيل_دونلودير_فيتش_بلين_تل` | `pyorbital.tlefile.Downloader.fetch_plain_tle` | دالة |
| `بيوربيتال_تليفيل_دونلودير_فيتش_سباسيتراك` | `pyorbital.tlefile.Downloader.fetch_spacetrack` | دالة |
| `بيوربيتال_تليفيل_فيتش` | `pyorbital.tlefile.fetch` | دالة |
| `بيوربيتال_تليفيل_كوليكت_فيليناميس` | `pyorbital.tlefile.collect_filenames` | دالة |
| `بيوربيتال_تليفيل_مين` | `pyorbital.tlefile.main` | دالة |
| `بيوربيتال_جيولوك_افهر_كومبوت_افهر_جكبس_لونلاتالت` | `pyorbital.geoloc_avhrr.compute_avhrr_gcps_lonlatalt` | دالة |
| `بيوربيتال_جيولوك_افهر_كومبوت_جكب_اكومولاتيد_سكواريد_ديستانسيس_إلى_ريفيرينك_لونلاتس` | `pyorbital.geoloc_avhrr.compute_gcp_accumulated_squared_distances_to_reference_lonlats` | دالة |
| `بيوربيتال_جيولوك_افهر_كومبوت_جكب_ديستانسيس_إلى_ريفيرينك_لونلاتس` | `pyorbital.geoloc_avhrr.compute_gcp_distances_to_reference_lonlats` | دالة |
| `بيوربيتال_جيولوك_افهر_يستيمات_وقت_اند_اتيتود_ديفياتيونس` | `pyorbital.geoloc_avhrr.estimate_time_and_attitude_deviations` | دالة |
| `بيوربيتال_جيولوك_افهر_يستيمات_وقت_وفسيت` | `pyorbital.geoloc_avhrr.estimate_time_offset` | دالة |
| `بيوربيتال_جيولوك_باوندينج_بوكس` | `pyorbital.geoloc.bounding_box` | دالة |
| `بيوربيتال_جيولوك_جلب_سينسور_انجليس` | `pyorbital.geoloc.get_sensor_angles` | دالة |
| `بيوربيتال_جيولوك_جلب_لونلاتالت` | `pyorbital.geoloc.get_lonlatalt` | دالة |
| `بيوربيتال_جيولوك_جيوديتيك_لات` | `pyorbital.geoloc.geodetic_lat` | دالة |
| `بيوربيتال_جيولوك_جيولوكات` | `pyorbital.geoloc.geolocate` | دالة |
| `بيوربيتال_جيولوك_سكان_جيوميتري` | `pyorbital.geoloc.ScanGeometry` | دالة |
| `بيوربيتال_جيولوك_سكان_جيوميتري_تيميس` | `pyorbital.geoloc.ScanGeometry.times` | دالة |
| `بيوربيتال_جيولوك_سكان_جيوميتري_فيكتورس` | `pyorbital.geoloc.ScanGeometry.vectors` | دالة |
| `بيوربيتال_جيولوك_سوبوينت` | `pyorbital.geoloc.subpoint` | دالة |
| `بيوربيتال_جيولوك_فنورم` | `pyorbital.geoloc.vnorm` | دالة |
| `بيوربيتال_جيولوك_قروتات` | `pyorbital.geoloc.qrotate` | دالة |
| `بيوربيتال_جيولوك_كواتيرنيون` | `pyorbital.geoloc.Quaternion` | دالة |
| `بيوربيتال_جيولوك_كواتيرنيون_روتاتيون_ماتريكس` | `pyorbital.geoloc.Quaternion.rotation_matrix` | دالة |
| `بيوربيتال_جيولوك_كومبوت_بيكسيلس` | `pyorbital.geoloc.compute_pixels` | دالة |
| `بيوربيتال_جيولوك_كومبوت_ياو_ستيرينج` | `pyorbital.geoloc.compute_yaw_steering` | دالة |
| `بيوربيتال_جيولوك_منورم` | `pyorbital.geoloc.mnorm` | دالة |
| `بيوربيتال_جيولوك_نورم` | `pyorbital.geoloc.norm` | دالة |
| `بيوربيتال_جيولوك_هنورم` | `pyorbital.geoloc.hnorm` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_اتمس` | `pyorbital.geoloc_instrument_definitions.atms` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_اسكات` | `pyorbital.geoloc_instrument_definitions.ascat` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر` | `pyorbital.geoloc_instrument_definitions.avhrr` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_40_جيوم` | `pyorbital.geoloc_instrument_definitions.avhrr_40_geom` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_جاك` | `pyorbital.geoloc_instrument_definitions.avhrr_gac` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_جاك_فروم_تيميس` | `pyorbital.geoloc_instrument_definitions.avhrr_gac_from_times` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_فروم_تيميس` | `pyorbital.geoloc_instrument_definitions.avhrr_from_times` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_كل_جيوم` | `pyorbital.geoloc_instrument_definitions.avhrr_all_geom` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_افهر_يدج_جيوم` | `pyorbital.geoloc_instrument_definitions.avhrr_edge_geom` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_امسوا` | `pyorbital.geoloc_instrument_definitions.amsua` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_بوشبروم_سواث` | `pyorbital.geoloc_instrument_definitions.PushbroomSwath` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_بوشبروم_سواث_سكان_جيوميتري` | `pyorbital.geoloc_instrument_definitions.PushbroomSwath.scan_geometry` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_سلستر_نادير` | `pyorbital.geoloc_instrument_definitions.slstr_nadir` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_سينجل_سطر_بوشبروم_سكان` | `pyorbital.geoloc_instrument_definitions.SingleLinePushbroomScan` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_سينجل_سطر_بوشبروم_سكان_انجليس` | `pyorbital.geoloc_instrument_definitions.SingleLinePushbroomScan.angles` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فوكال_بلان_وهيسكبروم_سكان` | `pyorbital.geoloc_instrument_definitions.FocalPlaneWhiskbroomScan` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فوكال_بلان_وهيسكبروم_سكان_الونج_تراك_انجليس` | `pyorbital.geoloc_instrument_definitions.FocalPlaneWhiskbroomScan.along_track_angles` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فوكال_بلان_وهيسكبروم_سكان_سكان_جيوميتري` | `pyorbital.geoloc_instrument_definitions.FocalPlaneWhiskbroomScan.scan_geometry` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فوكال_بلان_وهيسكبروم_سكان_كروس_تراك_انجليس` | `pyorbital.geoloc_instrument_definitions.FocalPlaneWhiskbroomScan.cross_track_angles` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فيرس` | `pyorbital.geoloc_instrument_definitions.viirs` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_فيرس_يدج_جيوم` | `pyorbital.geoloc_instrument_definitions.viirs_edge_geom` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مهس` | `pyorbital.geoloc_instrument_definitions.mhs` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مولتي_سطر_وهيسكبروم_سكان` | `pyorbital.geoloc_instrument_definitions.MultiLineWhiskbroomScan` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مولتي_سطر_وهيسكبروم_سكان_الونج_تراك_انجليس` | `pyorbital.geoloc_instrument_definitions.MultiLineWhiskbroomScan.along_track_angles` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مولتي_سطر_وهيسكبروم_سكان_سكان_جيوميتري` | `pyorbital.geoloc_instrument_definitions.MultiLineWhiskbroomScan.scan_geometry` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_مولتي_سطر_وهيسكبروم_سكان_كروس_تراك_انجليس` | `pyorbital.geoloc_instrument_definitions.MultiLineWhiskbroomScan.cross_track_angles` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_موهس_2` | `pyorbital.geoloc_instrument_definitions.mwhs2` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_هيرس_4` | `pyorbital.geoloc_instrument_definitions.hirs4` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_ولسي` | `pyorbital.geoloc_instrument_definitions.olci` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_وهيسكبروم_سكان` | `pyorbital.geoloc_instrument_definitions.WhiskbroomScan` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_وهيسكبروم_سكان_انجليس` | `pyorbital.geoloc_instrument_definitions.WhiskbroomScan.angles` | دالة |
| `بيوربيتال_جيولوك_ينسترومينت_ديفينيتيونس_وهيسكبروم_سكان_سكان_جيوميتري` | `pyorbital.geoloc_instrument_definitions.WhiskbroomScan.scan_geometry` | دالة |
| `بيوربيتال_دت_2_نب` | `pyorbital.dt2np` | دالة |
| `بيوربيتال_فيتش_تليس_اقرأ_إعداد` | `pyorbital.fetch_tles.read_config` | دالة |
| `بيوربيتال_فيتش_تليس_شغّل` | `pyorbital.fetch_tles.run` | دالة |
| `بيوربيتال_لوجير_تسجيل_عند` | `pyorbital.logger.logging_on` | دالة |
| `بيوربيتال_لوجير_تسجيل_وف` | `pyorbital.logger.logging_off` | دالة |
| `بيوربيتال_لوجير_جلب_لوجير` | `pyorbital.logger.get_logger` | دالة |
| `بيوربيتال_لوجير_ديبوج_عند` | `pyorbital.logger.debug_on` | دالة |
| `بيوربيتال_لوجير_نول_هاندلير` | `pyorbital.logger.NullHandler` | دالة |
| `بيوربيتال_لوجير_نول_هاندلير_يميت` | `pyorbital.logger.NullHandler.emit` | دالة |
| `بيوربيتال_وربيتال_جلب_وبسيرفير_لوك` | `pyorbital.orbital.get_observer_look` | دالة |
| `بيوربيتال_وربيتال_كيب_2_كسيز` | `pyorbital.orbital.kep2xyz` | دالة |
| `بيوربيتال_وربيتال_وربيت_يليمينتس` | `pyorbital.orbital.OrbitElements` | دالة |
| `بيوربيتال_وربيتال_وربيت_يليمينتس_بوسيتيون_فيكتور_ين_وربيتال_بلان` | `pyorbital.orbital.OrbitElements.position_vector_in_orbital_plane` | دالة |
| `بيوربيتال_وربيتال_وربيت_يليمينتس_فيلوسيتي_عند_ابوجي` | `pyorbital.orbital.OrbitElements.velocity_at_apogee` | دالة |
| `بيوربيتال_وربيتال_وربيت_يليمينتس_فيلوسيتي_عند_بيريجي` | `pyorbital.orbital.OrbitElements.velocity_at_perigee` | دالة |
| `بيوربيتال_وربيتال_وربيتال` | `pyorbital.orbital.Orbital` | دالة |
| `بيوربيتال_وربيتال_وربيتال_جد_اوس` | `pyorbital.orbital.Orbital.find_aos` | دالة |
| `بيوربيتال_وربيتال_وربيتال_جد_اول` | `pyorbital.orbital.Orbital.find_aol` | دالة |
| `بيوربيتال_وربيتال_وربيتال_جلب_آخر_ان_وقت` | `pyorbital.orbital.Orbital.get_last_an_time` | دالة |
| `بيوربيتال_وربيتال_وربيتال_جلب_التالي_باسيس` | `pyorbital.orbital.Orbital.get_next_passes` | دالة |
| `بيوربيتال_وربيتال_وربيتال_جلب_بوسيتيون` | `pyorbital.orbital.Orbital.get_position` | دالة |
| `بيوربيتال_وربيتال_وربيتال_جلب_لونلاتالت` | `pyorbital.orbital.Orbital.get_lonlatalt` | دالة |
| `بيوربيتال_وربيتال_وربيتال_جلب_وبسيرفير_لوك` | `pyorbital.orbital.Orbital.get_observer_look` | دالة |
| `بيوربيتال_وربيتال_وربيتال_جلب_وربيت_رقم` | `pyorbital.orbital.Orbital.get_orbit_number` | دالة |
| `بيوربيتال_وربيتال_وربيتال_جلب_يكواتوريال_كروسينج_وقت` | `pyorbital.orbital.Orbital.get_equatorial_crossing_time` | دالة |
| `بيوربيتال_وربيتال_وربيتال_خطأ` | `pyorbital.orbital.OrbitalError` | دالة |
| `بيوربيتال_وربيتال_وربيتال_وتك_2_لوكال` | `pyorbital.orbital.Orbital.utc2local` | دالة |
| `بيوربيتال_استرونومي_A` | `pyorbital.astronomy.A` | ثابت |
| `بيوربيتال_استرونومي_F` | `pyorbital.astronomy.F` | ثابت |
| `بيوربيتال_استرونومي_مفاكتور` | `pyorbital.astronomy.MFACTOR` | ثابت |
| `بيوربيتال_تليفيل_ISO_TIME_فورمات` | `pyorbital.tlefile.ISO_TIME_FORMAT` | ثابت |
| `بيوربيتال_تليفيل_PKG_إعداد_DIR` | `pyorbital.tlefile.PKG_CONFIG_DIR` | ثابت |
| `بيوربيتال_تليفيل_SATID_TABLE` | `pyorbital.tlefile.SATID_TABLE` | ثابت |
| `بيوربيتال_تليفيل_SATID_قيم` | `pyorbital.tlefile.SATID_VALUES` | ثابت |
| `بيوربيتال_تليفيل_بلاتفورم_NAMES_TABLE` | `pyorbital.tlefile.PLATFORM_NAMES_TABLE` | ثابت |
| `بيوربيتال_تليفيل_بلاتفورم_قيم` | `pyorbital.tlefile.PLATFORM_VALUES` | ثابت |
| `بيوربيتال_جيولوك_A` | `pyorbital.geoloc.A` | ثابت |
| `بيوربيتال_جيولوك_B` | `pyorbital.geoloc.B` | ثابت |
| `بيوربيتال_جيولوك_OMEGA_EARTH` | `pyorbital.geoloc.OMEGA_EARTH` | ثابت |
| `بيوربيتال_وربيتال_A` | `pyorbital.orbital.A` | ثابت |
| `بيوربيتال_وربيتال_AE` | `pyorbital.orbital.AE` | ثابت |
| `بيوربيتال_وربيتال_CK2` | `pyorbital.orbital.CK2` | ثابت |
| `بيوربيتال_وربيتال_CK4` | `pyorbital.orbital.CK4` | ثابت |
| `بيوربيتال_وربيتال_E6A` | `pyorbital.orbital.E6A` | ثابت |
| `بيوربيتال_وربيتال_ECC_ALL` | `pyorbital.orbital.ECC_ALL` | ثابت |
| `بيوربيتال_وربيتال_ECC_EPS` | `pyorbital.orbital.ECC_EPS` | ثابت |
| `بيوربيتال_وربيتال_ECC_LIMIT_HIGH` | `pyorbital.orbital.ECC_LIMIT_HIGH` | ثابت |
| `بيوربيتال_وربيتال_ECC_LIMIT_LOW` | `pyorbital.orbital.ECC_LIMIT_LOW` | ثابت |
| `بيوربيتال_وربيتال_EPS_COS` | `pyorbital.orbital.EPS_COS` | ثابت |
| `بيوربيتال_وربيتال_F` | `pyorbital.orbital.F` | ثابت |
| `بيوربيتال_وربيتال_KS` | `pyorbital.orbital.KS` | ثابت |
| `بيوربيتال_وربيتال_NR_EPS` | `pyorbital.orbital.NR_EPS` | ثابت |
| `بيوربيتال_وربيتال_S` | `pyorbital.orbital.S` | ثابت |
| `بيوربيتال_وربيتال_S0` | `pyorbital.orbital.S0` | ثابت |
| `بيوربيتال_وربيتال_SGDP4_DEEP_NORM` | `pyorbital.orbital.SGDP4_DEEP_NORM` | ثابت |
| `بيوربيتال_وربيتال_SGDP4_NEAR_NORM` | `pyorbital.orbital.SGDP4_NEAR_NORM` | ثابت |
| `بيوربيتال_وربيتال_SGDP4_NEAR_SIMP` | `pyorbital.orbital.SGDP4_NEAR_SIMP` | ثابت |
| `بيوربيتال_وربيتال_SGDP4_ZERO_ECC` | `pyorbital.orbital.SGDP4_ZERO_ECC` | ثابت |
| `بيوربيتال_وربيتال_XJ3` | `pyorbital.orbital.XJ3` | ثابت |
| `بيوربيتال_وربيتال_XKE` | `pyorbital.orbital.XKE` | ثابت |
| `بيوربيتال_وربيتال_ا3وفك2` | `pyorbital.orbital.A3OVK2` | ثابت |
| `بيوربيتال_وربيتال_سيكدي` | `pyorbital.orbital.SECDAY` | ثابت |
| `بيوربيتال_وربيتال_قومس2ت` | `pyorbital.orbital.QOMS2T` | ثابت |
| `بيوربيتال_وربيتال_كسكمبير` | `pyorbital.orbital.XKMPER` | ثابت |
| `بيوربيتال_وربيتال_كسمنبدا` | `pyorbital.orbital.XMNPDA` | ثابت |
