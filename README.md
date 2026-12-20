# مكتبة mrtparse للغة APL

مكتبة mrtparse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mrtparse`.

## التثبيت

```
عمار مكتبة تحميل mrtparse
```

أو من داخل مشروعك:

```apl
استورد mrtparse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mrtparse`، فلازم تكون متسطبة:

```
pip install mrtparse
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 64، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إم_آر_تي_بارس_أساس_اس_ريبر` | `mrtparse.base.as_repr` | دالة |
| `إم_آر_تي_بارس_أساس_اس_طول` | `mrtparse.base.as_len` | دالة |
| `إم_آر_تي_بارس_أساس_اف_نوم` | `mrtparse.base.af_num` | دالة |
| `إم_آر_تي_بارس_أساس_مرت_فورمات_خطأ` | `mrtparse.base.MrtFormatError` | دالة |
| `إم_آر_تي_بارس_أساس_نلري` | `mrtparse.base.Nlri` | دالة |
| `إم_آر_تي_بارس_أساس_نلري_ونباك` | `mrtparse.base.Nlri.unpack` | دالة |
| `إم_آر_تي_بارس_أساس_نلري_ونباك_ل_3_فبن` | `mrtparse.base.Nlri.unpack_l3vpn` | دالة |
| `إم_آر_تي_بارس_أساس_هل_أضف_مسار` | `mrtparse.base.is_add_path` | دالة |
| `إم_آر_تي_بارس_افي_سبيك_ريب` | `mrtparse.AfiSpecRib` | دالة |
| `إم_آر_تي_بارس_افي_سبيك_ريب_ونباك` | `mrtparse.AfiSpecRib.unpack` | دالة |
| `إم_آر_تي_بارس_بارامس_اعكس_ديفاولتديكت` | `mrtparse.params.reverse_defaultdict` | دالة |
| `إم_آر_تي_بارس_بجب_4_مب` | `mrtparse.Bgp4Mp` | دالة |
| `إم_آر_تي_بارس_بجب_4_مب_ونباك` | `mrtparse.Bgp4Mp.unpack` | دالة |
| `إم_آر_تي_بارس_بجب_اتر` | `mrtparse.BgpAttr` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك` | `mrtparse.BgpAttr.unpack` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_اتر_ضبط` | `mrtparse.BgpAttr.unpack_attr_set` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_اجريجاتور` | `mrtparse.BgpAttr.unpack_aggregator` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_اس_4_اجريجاتور` | `mrtparse.BgpAttr.unpack_as4_aggregator` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_اس_4_مسار` | `mrtparse.BgpAttr.unpack_as4_path` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_اس_مسار` | `mrtparse.BgpAttr.unpack_as_path` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_التالي_هوب` | `mrtparse.BgpAttr.unpack_next_hop` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_كلوستير_قائمة` | `mrtparse.BgpAttr.unpack_cluster_list` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_كومونيتي` | `mrtparse.BgpAttr.unpack_community` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_لارج_كومونيتي` | `mrtparse.BgpAttr.unpack_large_community` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_لوكال_بريف` | `mrtparse.BgpAttr.unpack_local_pref` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_مب_ريتش_نلري` | `mrtparse.BgpAttr.unpack_mp_reach_nlri` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_مب_ونريتش_نلري` | `mrtparse.BgpAttr.unpack_mp_unreach_nlri` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_مولتي_يكسيت_ديسك` | `mrtparse.BgpAttr.unpack_multi_exit_disc` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_وريجين` | `mrtparse.BgpAttr.unpack_origin` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_وريجيناتور_يد` | `mrtparse.BgpAttr.unpack_originator_id` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_يجب` | `mrtparse.BgpAttr.unpack_aigp` | دالة |
| `إم_آر_تي_بارس_بجب_اتر_ونباك_يكستينديد_كومونيتيس` | `mrtparse.BgpAttr.unpack_extended_communities` | دالة |
| `إم_آر_تي_بارس_بجب_ميساج` | `mrtparse.BgpMessage` | دالة |
| `إم_آر_تي_بارس_بجب_ميساج_ونباك` | `mrtparse.BgpMessage.unpack` | دالة |
| `إم_آر_تي_بارس_بجب_ميساج_ونباك_افتح` | `mrtparse.BgpMessage.unpack_open` | دالة |
| `إم_آر_تي_بارس_بجب_ميساج_ونباك_حدّث` | `mrtparse.BgpMessage.unpack_update` | دالة |
| `إم_آر_تي_بارس_بجب_ميساج_ونباك_راوت_ريفريش` | `mrtparse.BgpMessage.unpack_route_refresh` | دالة |
| `إم_آر_تي_بارس_بجب_ميساج_ونباك_نوتيفيكاتيون` | `mrtparse.BgpMessage.unpack_notification` | دالة |
| `إم_آر_تي_بارس_بير_فهرس_تابل` | `mrtparse.PeerIndexTable` | دالة |
| `إم_آر_تي_بارس_بير_فهرس_تابل_ونباك` | `mrtparse.PeerIndexTable.unpack` | دالة |
| `إم_آر_تي_بارس_بير_ينتريس` | `mrtparse.PeerEntries` | دالة |
| `إم_آر_تي_بارس_بير_ينتريس_ونباك` | `mrtparse.PeerEntries.unpack` | دالة |
| `إم_آر_تي_بارس_تابل_فرّغ` | `mrtparse.TableDump` | دالة |
| `إم_آر_تي_بارس_تابل_فرّغ_ونباك` | `mrtparse.TableDump.unpack` | دالة |
| `إم_آر_تي_بارس_ريب_جينيريك` | `mrtparse.RibGeneric` | دالة |
| `إم_آر_تي_بارس_ريب_جينيريك_ونباك` | `mrtparse.RibGeneric.unpack` | دالة |
| `إم_آر_تي_بارس_ريب_ينتريس` | `mrtparse.RibEntries` | دالة |
| `إم_آر_تي_بارس_ريب_ينتريس_ونباك` | `mrtparse.RibEntries.unpack` | دالة |
| `إم_آر_تي_بارس_ريدير` | `mrtparse.Reader` | دالة |
| `إم_آر_تي_بارس_ريدير_أغلق` | `mrtparse.Reader.close` | دالة |
| `إم_آر_تي_بارس_ريدير_التالي` | `mrtparse.Reader.next` | دالة |
| `إم_آر_تي_بارس_ريدير_ونباك_تد_ف_2` | `mrtparse.Reader.unpack_td_v2` | دالة |
| `إم_آر_تي_بارس_ريدير_ونباك_مسج` | `mrtparse.Reader.unpack_msg` | دالة |
| `إم_آر_تي_بارس_ريدير_ونباك_هدر` | `mrtparse.Reader.unpack_hdr` | دالة |
| `إم_آر_تي_بارس_مرت` | `mrtparse.Mrt` | دالة |
| `إم_آر_تي_بارس_مرت_ونباك` | `mrtparse.Mrt.unpack` | دالة |
| `إم_آر_تي_بارس_وبت_بارامس` | `mrtparse.OptParams` | دالة |
| `إم_آر_تي_بارس_وبت_بارامس_ونباك` | `mrtparse.OptParams.unpack` | دالة |
| `إم_آر_تي_بارس_وبت_بارامس_ونباك_أضف_مسار` | `mrtparse.OptParams.unpack_add_path` | دالة |
| `إم_آر_تي_بارس_وبت_بارامس_ونباك_جراسيفول_ريستارت` | `mrtparse.OptParams.unpack_graceful_restart` | دالة |
| `إم_آر_تي_بارس_وبت_بارامس_ونباك_سوبورت_اس_4` | `mrtparse.OptParams.unpack_support_as4` | دالة |
| `إم_آر_تي_بارس_وبت_بارامس_ونباك_كابابيليتيس` | `mrtparse.OptParams.unpack_capabilities` | دالة |
| `إم_آر_تي_بارس_وبت_بارامس_ونباك_مولتي_يكست` | `mrtparse.OptParams.unpack_multi_ext` | دالة |
| `إم_آر_تي_بارس_وبت_بارامس_ونباك_ورف` | `mrtparse.OptParams.unpack_orf` | دالة |
| `إم_آر_تي_بارس_BZ2_MAGIC` | `mrtparse.BZ2_MAGIC` | ثابت |
| `إم_آر_تي_بارس_GZIP_MAGIC` | `mrtparse.GZIP_MAGIC` | ثابت |
| `إم_آر_تي_بارس_LBL_بوتوم` | `mrtparse.LBL_BOTTOM` | ثابت |
| `إم_آر_تي_بارس_LBL_ويثدراون` | `mrtparse.LBL_WITHDRAWN` | ثابت |
| `إم_آر_تي_بارس_أساس_LBL_بوتوم` | `mrtparse.base.LBL_BOTTOM` | ثابت |
| `إم_آر_تي_بارس_أساس_LBL_ويثدراون` | `mrtparse.base.LBL_WITHDRAWN` | ثابت |
| `إم_آر_تي_بارس_بارامس_LBL_بوتوم` | `mrtparse.params.LBL_BOTTOM` | ثابت |
| `إم_آر_تي_بارس_بارامس_LBL_ويثدراون` | `mrtparse.params.LBL_WITHDRAWN` | ثابت |
