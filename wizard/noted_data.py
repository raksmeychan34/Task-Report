# -*- coding: utf-8 -*-
"""Static reference data for the NOTED sheet, extracted directly from the
real GDT e-filing template. Shared by all task_report wizards (Sales,
Purchases) since this sheet's content is identical and never changes
per-report.
"""

COUNTRIES = [[93, "អាហ្វហ្គានីស្ថាន", "Afghanistan"], [355, "អាល់បានី", "Albania"], [213, "អាល់ហ្សេរី", "Algeria"], [1684, "សាម័រ អាមេរិកាំង", "American Samoa"], [376, "អង់ដូរ៉ា", "Andorra"], [244, "អង់ហ្គោឡា", "Angola"], [1264, "អង់ហ្គីឡា", "Anguilla"], [672, "អង់តាក់ទិក", "Antarctica"], [1268, "អង់ទីហ្គានិងបាប៊ូដ", "Antigua and Barbuda"], [54, "អាហ្សង់ទីន", "Argentina"], [374, "អាមេនី", "Armenia"], [297, "អារូបា", "Aruba"], [61, "អូស្ត្រាលី", "Australia"], [43, "អូទ្រីស", "Austria"], [994, "អាស៊ែបៃហ្សង់", "Azerbaijan"], [1242, "បាហាម៉ា", "Bahamas"], [973, "បារ៉ែន", "Bahrain"], [880, "បង់ក្លាដែស", "Bangladesh"], [1246, "បាបាដុស", "Barbados"], [375, "បេឡារុស", "Belarus"], [32, "បែលហ្ស៊ិក", "Belgium"], [501, "បេលី", "Belize"], [229, "បេណាំង", "Benin"], [1441, "ប៊ើមូតា", "Bermuda"], [975, "ប៊ូតង់", "Bhutan"], [591, "បូលីវី", "Bolivia, Plurinational State Of"], [387, "បូស្ន៊ីនិងហឺហ្ស៊េហ្គោវីណា", "Bosnia And Herzegovina"], [267, "បុតស្វាណា", "Botswana"], [55, "ប្រេស៊ីល", "Brazil"], [1284, "ចក្រភពអង់គ្លេសដែនសមុទ្រឥណ្ឌា", "British Indian Ocean Territory"], [673, "ព្រុយណេ", "Brunei Darussalam"], [359, "ប៊ុលហ្គារី", "Bulgaria"], [226, "បូគីណាហ្វាសូ", "Burkina Faso"], [257, "ប៊ូរុនឌី", "Burundi"], [855, "កម្ពុជា", "Cambodia"], [237, "កាមេរូន", "Cameroon"], [1, "កាណាដា", "Canada"], [238, "កាប់វែរ", "Cape Verde"], [345, "កោះខេមេន", "Cayman Islands"], [235, "ឆាដ", "Chad"], [56, "ឈីលី", "Chile"], [86, "ចិន", "China"], [57, "កូឡុំប៊ី", "Colombia"], [243, "កុងហ្គោ", "Congo"], [506, "កូស្តារីកា", "Costa Rica"], [385, "ក្រូអាស៊ី", "Croatia"], [53, "គុយបា", "Cuba"], [357, "ស៊ីប", "Cyprus"], [420, "សាធារណរដ្ឋឆែក", "Czech Republic"], [45, "ដាណឺម៉ាក", "Denmark"], [253, "ជីប៊ូទី", "Djibouti"], [1767, "ដូមីនីក", "Dominica"], [1809, "សាធារណរដ្ឋដូមីនីក", "Dominican Republic"], [593, "អេក្វាទ័រ", "Ecuador"], [20, "អេហ្ស៊ីប", "Egypt"], [291, "អេរីត្រេ", "Eritrea"], [372, "អេស្តូនី", "Estonia"], [251, "អេត្យូពី", "Ethiopia"], [679, "ហ្វីជី", "Fiji"], [358, "ហ្វាំងឡង់", "Finland"], [33, "បារាំង", "France"], [241, "ហ្គាបុង", "Gabon"], [220, "ហ្គំប៊ី", "Gambia"], [995, "ហ្សកហ្ស៊ី", "Georgia"], [49, "អាល្លឺម៉ង់", "Germany"], [233, "ហ្គាណា", "Ghana"], [30, "ក្រិក", "Greece"], [1473, "ហ្គ្រើណាដ", "Grenada"], [502, "ក្វាតេម៉ាឡា", "Guatemala"], [224, "ហ្គីណេ", "Guinea"], [592, "ហ្គីយ៉ាន", "Guyana"], [509, "ហៃទី", "Haiti"], [504, "ហុងឌូរ៉ាស", "Honduras"], [852, "ទីក្រុងហុងកុង", "Hong Kong"], [36, "ហុងគ្រី", "Hungary"], [354, "អ៊ីស្លង់", "Iceland"], [91, "ឥណ្ឌា", "India"], [62, "ឥណ្ឌូនេស៊ី", "Indonesia"], [98, "អ៊ីរ៉ង់", "Iran, Islamic Republic Of"], [964, "អ៊ីរ៉ាក់", "Iraq"], [353, "អៀរឡង់", "Ireland"], [972, "អ៊ីស្រាអែល", "Israel"], [39, "អ៊ីតាលី", "Italy"], [1876, "ហ្សាម៉ាអ៊ីក", "Jamaica"], [81, "ជប៉ុន", "Japan"], [962, "ហ៊្សកដានី", "Jordan"], [7, "កាហ្សាក់ស្ថាន", "Kazakhstan"], [254, "កេនយ៉ា", "Kenya"], [686, "គិរីបាទ", "Kiribati"], [850, "សាធារណរដ្ឋប្រជាធិបតេយ្យប្រជាមានិតកូរ៉េ", "Korea, Democratic People's Republic Of"], [82, "សាធារណរដ្ឋកូរ៉េ", "Korea, Republic Of"], [965, "កូវ៉ែត", "Kuwait"], [856, "សាធារណរដ្ឋប្រជាធិបតេយ្យប្រជាមានិតឡាវ", "Lao People's Democratic Republic"], [371, "ឡេតូនី", "Latvia"], [961, "លីបង់", "Lebanon"], [231, "លីបេរីយ៉ា", "Liberia"], [218, "លីប៊ី", "Libya"], [423, "លិចតិនស្តាញ", "Liechtenstein"], [370, "លីទុយអានី", "Lithuania"], [352, "លុចសំបួ", "Luxembourg"], [853, "ទីក្រុងម៉ាកាវ", "Macao"], [389, "ម៉ាសេដ្វាន", "Macedonia, The Former Yugoslav Republic Of"], [261, "ម៉ាដាហ្គាស្កា", "Madagascar"], [265, "ម៉ាឡាវី", "Malawi"], [60, "ម៉ាឡេស៊ី", "Malaysia"], [960, "ម៉ាល់ឌីវ", "Maldives"], [223, "ម៉ាលី", "Mali"], [356, "ម៉ាល់ត៍", "Malta"], [222, "ម៉ូរីតានី", "Mauritania"], [230, "ម៉ូរីស", "Mauritius"], [52, "ម៉ិកស៊ិក", "Mexico"], [373, "សាធារណរដ្ឋម៉ូដុលវ៉ា", "Moldova, Republic Of"], [377, "ម៉ូណាកូ", "Monaco"], [976, "ម៉ុងហ្គោលី", "Mongolia"], [382, "ម៉ុងតេណេហ្គ្រោ", "Montenegro"], [212, "ម៉ារ៉ុក", "Morocco"], [258, "ម៉ូសំប៊ិក", "Mozambique"], [95, "មីយ៉ាន់ម៉ា", "Myanmar"], [264, "ណាមីប៊ី", "Namibia"], [977, "នេប៉ាល់", "Nepal"], [31, "ហូឡង់", "Netherlands"], [64, "នូវែលសេឡង់", "New Zealand"], [505, "នីការ៉ាហ្គា", "Nicaragua"], [227, "នីហ្សេរីយ៉ា", "Nigeria"], [47, "ន័រវែស", "Norway"], [968, "អូម៉ង់", "Oman"], [92, "បាគីស្ថាន", "Pakistan"], [970, "ប៉ាឡេស្ទីន", "Palestine"], [507, "ប៉ាណាម៉ា", "Panama"], [675, "ប៉ាពូអាស៊ីនូវែលហ្គីណេ", "Papua New Guinea"], [595, "ប៉ារ៉ាហ្គាយ", "Paraguay"], [51, "ប៉េរូ", "Peru"], [63, "ហ្វីលីពីន", "Philippines"], [48, "ប៉ូឡូញ", "Poland"], [351, "ព័រទុយហ្គាល់", "Portugal"], [974, "កាតា", "Qatar"], [225, "កូតឌីវ័រ", "Republic of Côte d'Ivoire"], [503, "សាធារណរដ្ឋអេលសាល់វ៉ាឌ័រ", "Republic of El Salvador"], [383, "សាធារណរដ្ឋកូសូវ៉ូ", "Republic of Kosovo"], [692, "កោះម៉ាស្យល", "Republic of the Marshall Islands"], [40, "រូម៉ានី", "Romania"], [7, "សហព័ន្ធរុស្ស៊ី", "Russian Federation"], [250, "រវ៉ាន់ដា", "Rwanda"], [1869, "សុំាងឃីត និងនេវីស", "Saint Kitts and Nevis"], [212, "សាម័រ", "Samoa"], [966, "អារ៉ាប៊ីសាអូឌីត", "Saudi Arabia"], [44, "ស្កុតឡេន", "Scotland"], [221, "សេណេហ្គាល់", "Senegal"], [381, "ស៊ែប៊ី", "Serbia"], [248, "សីស្ហែល", "Seychelles"], [232, "សៀរ៉ាឡេអូន", "Sierra Leone"], [65, "សិង្ហបុរី", "Singapore"], [421, "ស្លូវ៉ាគី", "Slovakia"], [386, "ស្លូវេនី", "Slovenia"], [677, "កោះសូឡូម៉ូន", "Solomon Islands"], [252, "សូម៉ាលី", "Somalia"], [27, "អាហ្វ្រិកខាងត្បូង", "South Africa"], [34, "អេស្ប៉ាញ", "Spain"], [94, "ស្រីលង្កា", "Sri Lanka"], [249, "ស៊ូដង់", "Sudan"], [597, "សូរីណាម", "Suriname"], [268, "ស្វាស៊ីឡង់", "Swaziland"], [46, "ស៊ុយអែត", "Sweden"], [41, "ស្វីស", "Switzerland"], [963, "សាធារណរដ្ឋស៊ីរី", "Syrian Arab Republic"], [886, "តៃវ៉ាន់", "Taiwan, Province Of China"], [992, "តាហ្ស៊ីគីស្ថាន", "Tajikistan"], [255, "តង់សានី", "Tanzania, United Republic Of"], [66, "ថៃ", "Thailand"], [853, "តំបន់រដ្ឋបាលពិសេសម៉ាកាវ នៃសាធារណរដ្ឋប្រជាម៉ានិតចិន", "The Macao Special Administrative Region Of The People's Republic Of China"], [243, "ទីម័រខាងកើត", "Timor-Leste"], [228, "តូហ្គោ", "Togo"], [1868, "ទ្រីនីដាដនិងតូបាហ្គោ", "Trinidad And Tobago"], [216, "ទុយនីស៊ី", "Tunisia"], [90, "តួកគី", "Turkey"], [993, "តួកម៉េនីស្ថាន", "Turkmenistan"], [688, "ទូវ៉ាលូ", "Tuvalu"], [256, "អ៊ូហ្គង់ដា", "Uganda"], [380, "អ៊ុយក្រែន", "Ukraine"], [971, "អេមីរ៉ាតអារ៉ាប់រួម", "United Arab Emirates"], [44, "ចក្រភពអង់គ្លេស", "United Kingdom"], [1, "សហរដ្ឋអាមេរិក", "United States"], [598, "អ៊ុយរូហ្គាយ", "Uruguay"], [998, "អ៊ូសបេគីស្ថាន", "Uzbekistan"], [678, "វ៉ានូទូ", "Vanuatu"], [379, "ទីក្រុងហូលី", "Vatican City"], [58, "វ៉េណេស៊ុយអេឡា", "Venezuela, Bolivarian Republic Of"], [84, "វៀតណាម", "Vietnam"], [681, "វែល", "Wales"], [967, "យេម៉ែន", "Yemen"], [381, "យូហ្គោស្លាវី", "Yugoslavia"], [263, "សំប៊ី", "Zambia"], [263, "ស៊ីមបាវ៉េ", "Zimbabwe"]]

BUYER_TYPES = [[1, "បុគ្គលជាប់អាករ"], [2, "បុគ្គលមិនជាប់អាករ"], [3, "ក្រុមហ៊ុនក្រៅប្រទេស"]]

ID_TYPE_NOTES = ["លេខសម្គាល់ *", "លេខអត្តសញ្ញាណសារពើពន្ធ", "លេខអត្តសញ្ញាណប័ណ្ណ / TID / លិខិតឆ្លងដែន", "លេខសម្គាល់សហគ្រាសនៅក្រៅប្រទេស"]

WHT_RATES = [[0, "លើកលែង"], [1, 0.01], [5, 0.05]]

SECTORS = [[0, "វិស័យផ្សេងៗ"], [1, "CMT"]]

SUPPLY_TYPES = [[1, "អតប អត្រា 10%"], [2, "អតប អត្រា 0% (VAT0)"], [3, "មិនជាប់ អតប"], [5, "អតប បន្ទុករដ្ឋ"], [6, "អតប អត្រា​ 10% និងមិនជាប់ អតប"], [7, "អតប អត្រា​ 10% និងអតប អត្រា 0%"], [8, "អតប កាត់ទុកដោយរតនាគារជាតិ"]]

GENERAL_NOTES = ["តម្រូវឱ្យបញ្ចូលទិន្នន័យ", "ទម្រង់កាលបរិច្ឆេទ", "DD-MM-YYYY", "ចំនួនទឹកប្រាក់", "គ្រប់តម្លៃទាំងអស់នឹងត្រូវបង្គត់"]


def write_noted_sheet(workbook, header_fmt, cell_fmt, subheader_fmt):
    """Writes the NOTED reference sheet, matching the real template's
    layout: country codes in A:C, buyer types / id notes / withholding
    rates / sectors in E:F, supply types in H:I, general notes in K:L."""
    sheet = workbook.add_worksheet("NOTED")

    widths = {"A": 9.73, "B": 28.73, "C": 12, "E": 9.73, "F": 27.18,
               "H": 9.73, "I": 28.73, "K": 9.73, "L": 28.73}
    for col, w in widths.items():
        sheet.set_column(f"{col}:{col}", w)

    # country list header + rows
    sheet.merge_range("A1:C1", "បញ្ជីរាយលេខកូដប្រទេស", header_fmt)
    for i, (code, kh, en) in enumerate(COUNTRIES):
        r = i + 1
        sheet.write(r, 0, code, cell_fmt)
        sheet.write(r, 1, kh, cell_fmt)
        sheet.write(r, 2, en, cell_fmt)

    # buyer types
    sheet.merge_range("E1:F1", "ប្រភេទ * (ប្រភេទអ្នកផ្គត់ផ្គង់)", header_fmt)
    for i, (code, label) in enumerate(BUYER_TYPES):
        r = i + 1
        sheet.write(r, 4, code, cell_fmt)
        sheet.write(r, 5, label, cell_fmt)

    # id type notes (row 6 onward, single column E, descriptive lines)
    sheet.write(5, 4, "លេខសម្គាល់ *", subheader_fmt)
    for i, note in enumerate(ID_TYPE_NOTES):
        sheet.write(6 + i, 4, note, cell_fmt)

    # withholding tax rates
    sheet.merge_range("E11:F11", "អត្រាប្រាក់រំដោះពន្ធលើប្រាក់ចំណូល *", header_fmt)
    for i, (code, label) in enumerate(WHT_RATES):
        r = 11 + i
        sheet.write(r, 4, code, cell_fmt)
        sheet.write(r, 5, label, cell_fmt)

    # sectors
    sheet.merge_range("E16:F16", "វិស័យ", header_fmt)
    for i, (code, label) in enumerate(SECTORS):
        r = 16 + i
        sheet.write(r, 4, code, cell_fmt)
        sheet.write(r, 5, label, cell_fmt)

    # supply types
    sheet.merge_range("H1:I1", "ប្រភេទផ្គត់ផ្គង់ទំនិញ ឬសេវាកម្ម", header_fmt)
    for i, (code, label) in enumerate(SUPPLY_TYPES):
        r = i + 1
        sheet.write(r, 7, code, cell_fmt)
        sheet.write(r, 8, label, cell_fmt)

    # general notes
    sheet.merge_range("K1:L1", "*", header_fmt)
    for i, note in enumerate(GENERAL_NOTES):
        sheet.merge_range(1 + i, 10, 1 + i, 11, note, cell_fmt)