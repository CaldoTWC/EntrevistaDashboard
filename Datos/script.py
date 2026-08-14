import pandas as pd
import json

print("Iniciando procesamiento completo del dataset...")

# ==========================================================
# MAPEO ESTÁTICO: país -> [continente, código ISO2]
# Precalculado una sola vez (no requiere instalar nada extra,
# solo pandas, que ya tenías instalado).
# ==========================================================
COUNTRY_MAPPING = {
    'Afghanistan': ['Asia', 'AF'],
    'Albania': ['Europe', 'AL'],
    'Algeria': ['Africa', 'DZ'],
    'American Samoa': ['Oceania', 'AS'],
    'Andorra': ['Europe', 'AD'],
    'Angola': ['Africa', 'AO'],
    'Anguilla': ['Americas', 'AI'],
    'Antigua and Barbuda': ['Americas', 'AG'],
    'Argentina': ['Americas', 'AR'],
    'Armenia': ['Asia', 'AM'],
    'Aruba': ['Americas', 'AW'],
    'Australia': ['Oceania', 'AU'],
    'Austria': ['Europe', 'AT'],
    'Azerbaijan': ['Asia', 'AZ'],
    'Bahamas': ['Americas', 'BS'],
    'Bahrain': ['Asia', 'BH'],
    'Bangladesh': ['Asia', 'BD'],
    'Barbados': ['Americas', 'BB'],
    'Belarus': ['Europe', 'BY'],
    'Belgium': ['Europe', 'BE'],
    'Belize': ['Americas', 'BZ'],
    'Benin': ['Africa', 'BJ'],
    'Bermuda': ['Americas', 'BM'],
    'Bhutan': ['Asia', 'BT'],
    'Bolivia': ['Americas', 'BO'],
    'Bonaire Sint Eustatius and Saba': ['Americas', 'BQ'],
    'Bosnia and Herzegovina': ['Europe', 'BA'],
    'Botswana': ['Africa', 'BW'],
    'Brazil': ['Americas', 'BR'],
    'British Virgin Islands': ['Americas', 'VG'],
    'Brunei': ['Asia', 'BN'],
    'Bulgaria': ['Europe', 'BG'],
    'Burkina Faso': ['Africa', 'BF'],
    'Burundi': ['Africa', 'BI'],
    'Cambodia': ['Asia', 'KH'],
    'Cameroon': ['Africa', 'CM'],
    'Canada': ['Americas', 'CA'],
    'Cape Verde': ['Africa', 'CV'],
    'Cayman Islands': ['Americas', 'KY'],
    'Central African Republic': ['Africa', 'CF'],
    'Chad': ['Africa', 'TD'],
    'Chile': ['Americas', 'CL'],
    'China': ['Asia', 'CN'],
    'Colombia': ['Americas', 'CO'],
    'Comoros': ['Africa', 'KM'],
    'Congo': ['Africa', 'CG'],
    'Cook Islands': ['Oceania', 'CK'],
    'Costa Rica': ['Americas', 'CR'],
    "Cote d'Ivoire": ['Africa', 'CI'],
    'Croatia': ['Europe', 'HR'],
    'Cuba': ['Americas', 'CU'],
    'Curacao': ['Americas', 'CW'],
    'Cyprus': ['Asia', 'CY'],
    'Czechia': ['Europe', 'CZ'],
    'Democratic Republic of Congo': ['Africa', 'CD'],
    'Denmark': ['Europe', 'DK'],
    'Djibouti': ['Africa', 'DJ'],
    'Dominica': ['Americas', 'DM'],
    'Dominican Republic': ['Americas', 'DO'],
    'East Timor': ['Asia', 'TL'],
    'Ecuador': ['Americas', 'EC'],
    'Egypt': ['Africa', 'EG'],
    'El Salvador': ['Americas', 'SV'],
    'Equatorial Guinea': ['Africa', 'GQ'],
    'Eritrea': ['Africa', 'ER'],
    'Estonia': ['Europe', 'EE'],
    'Eswatini': ['Africa', 'SZ'],
    'Ethiopia': ['Africa', 'ET'],
    'Falkland Islands': ['Americas', 'FK'],
    'Faroe Islands': ['Europe', 'FO'],
    'Fiji': ['Oceania', 'FJ'],
    'Finland': ['Europe', 'FI'],
    'France': ['Europe', 'FR'],
    'French Guiana': ['Americas', 'GF'],
    'French Polynesia': ['Oceania', 'PF'],
    'Gabon': ['Africa', 'GA'],
    'Gambia': ['Africa', 'GM'],
    'Georgia': ['Asia', 'GE'],
    'Germany': ['Europe', 'DE'],
    'Ghana': ['Africa', 'GH'],
    'Gibraltar': ['Europe', 'GI'],
    'Greece': ['Europe', 'GR'],
    'Greenland': ['Americas', 'GL'],
    'Grenada': ['Americas', 'GD'],
    'Guadeloupe': ['Americas', 'GP'],
    'Guam': ['Oceania', 'GU'],
    'Guatemala': ['Americas', 'GT'],
    'Guernsey': ['Europe', 'GG'],
    'Guinea': ['Africa', 'GN'],
    'Guinea-Bissau': ['Africa', 'GW'],
    'Guyana': ['Americas', 'GY'],
    'Haiti': ['Americas', 'HT'],
    'Honduras': ['Americas', 'HN'],
    'Hong Kong': ['Asia', 'HK'],
    'Hungary': ['Europe', 'HU'],
    'Iceland': ['Europe', 'IS'],
    'India': ['Asia', 'IN'],
    'Indonesia': ['Asia', 'ID'],
    'Iran': ['Asia', 'IR'],
    'Iraq': ['Asia', 'IQ'],
    'Ireland': ['Europe', 'IE'],
    'Isle of Man': ['Europe', 'IM'],
    'Israel': ['Asia', 'IL'],
    'Italy': ['Europe', 'IT'],
    'Jamaica': ['Americas', 'JM'],
    'Japan': ['Asia', 'JP'],
    'Jersey': ['Europe', 'JE'],
    'Jordan': ['Asia', 'JO'],
    'Kazakhstan': ['Asia', 'KZ'],
    'Kenya': ['Africa', 'KE'],
    'Kiribati': ['Oceania', 'KI'],
    'Kosovo': ['Europe', 'XK'],
    'Kuwait': ['Asia', 'KW'],
    'Kyrgyzstan': ['Asia', 'KG'],
    'Laos': ['Asia', 'LA'],
    'Latvia': ['Europe', 'LV'],
    'Lebanon': ['Asia', 'LB'],
    'Lesotho': ['Africa', 'LS'],
    'Liberia': ['Africa', 'LR'],
    'Libya': ['Africa', 'LY'],
    'Liechtenstein': ['Europe', 'LI'],
    'Lithuania': ['Europe', 'LT'],
    'Luxembourg': ['Europe', 'LU'],
    'Macao': ['Asia', 'MO'],
    'Madagascar': ['Africa', 'MG'],
    'Malawi': ['Africa', 'MW'],
    'Malaysia': ['Asia', 'MY'],
    'Maldives': ['Asia', 'MV'],
    'Mali': ['Africa', 'ML'],
    'Malta': ['Europe', 'MT'],
    'Marshall Islands': ['Oceania', 'MH'],
    'Martinique': ['Americas', 'MQ'],
    'Mauritania': ['Africa', 'MR'],
    'Mauritius': ['Africa', 'MU'],
    'Mayotte': ['Africa', 'YT'],
    'Mexico': ['Americas', 'MX'],
    'Micronesia': ['Oceania', 'FM'],
    'Moldova': ['Europe', 'MD'],
    'Monaco': ['Europe', 'MC'],
    'Mongolia': ['Asia', 'MN'],
    'Montenegro': ['Europe', 'ME'],
    'Montserrat': ['Americas', 'MS'],
    'Morocco': ['Africa', 'MA'],
    'Mozambique': ['Africa', 'MZ'],
    'Myanmar': ['Asia', 'MM'],
    'Namibia': ['Africa', 'NA'],
    'Nauru': ['Oceania', 'NR'],
    'Nepal': ['Asia', 'NP'],
    'Netherlands': ['Europe', 'NL'],
    'New Caledonia': ['Oceania', 'NC'],
    'New Zealand': ['Oceania', 'NZ'],
    'Nicaragua': ['Americas', 'NI'],
    'Niger': ['Africa', 'NE'],
    'Nigeria': ['Africa', 'NG'],
    'Niue': ['Oceania', 'NU'],
    'North Korea': ['Asia', 'KP'],
    'North Macedonia': ['Europe', 'MK'],
    'Northern Mariana Islands': ['Oceania', 'MP'],
    'Norway': ['Europe', 'NO'],
    'Oman': ['Asia', 'OM'],
    'Pakistan': ['Asia', 'PK'],
    'Palau': ['Oceania', 'PW'],
    'Palestine': ['Asia', 'PS'],
    'Panama': ['Americas', 'PA'],
    'Papua New Guinea': ['Oceania', 'PG'],
    'Paraguay': ['Americas', 'PY'],
    'Peru': ['Americas', 'PE'],
    'Philippines': ['Asia', 'PH'],
    'Poland': ['Europe', 'PL'],
    'Portugal': ['Europe', 'PT'],
    'Puerto Rico': ['Americas', 'PR'],
    'Qatar': ['Asia', 'QA'],
    'Reunion': ['Africa', 'RE'],
    'Romania': ['Europe', 'RO'],
    'Russia': ['Europe', 'RU'],
    'Rwanda': ['Africa', 'RW'],
    'Saint Barthelemy': ['Americas', 'BL'],
    'Saint Helena': ['Africa', 'SH'],
    'Saint Kitts and Nevis': ['Americas', 'KN'],
    'Saint Lucia': ['Americas', 'LC'],
    'Saint Martin (French part)': ['Americas', 'MF'],
    'Saint Pierre and Miquelon': ['Americas', 'PM'],
    'Saint Vincent and the Grenadines': ['Americas', 'VC'],
    'Samoa': ['Oceania', 'WS'],
    'San Marino': ['Europe', 'SM'],
    'Sao Tome and Principe': ['Africa', 'ST'],
    'Saudi Arabia': ['Asia', 'SA'],
    'Senegal': ['Africa', 'SN'],
    'Serbia': ['Europe', 'RS'],
    'Seychelles': ['Africa', 'SC'],
    'Sierra Leone': ['Africa', 'SL'],
    'Singapore': ['Asia', 'SG'],
    'Sint Maarten (Dutch part)': ['Americas', 'SX'],
    'Slovakia': ['Europe', 'SK'],
    'Slovenia': ['Europe', 'SI'],
    'Solomon Islands': ['Oceania', 'SB'],
    'Somalia': ['Africa', 'SO'],
    'South Africa': ['Africa', 'ZA'],
    'South Korea': ['Asia', 'KR'],
    'South Sudan': ['Africa', 'SS'],
    'Spain': ['Europe', 'ES'],
    'Sri Lanka': ['Asia', 'LK'],
    'Sudan': ['Africa', 'SD'],
    'Suriname': ['Americas', 'SR'],
    'Sweden': ['Europe', 'SE'],
    'Switzerland': ['Europe', 'CH'],
    'Syria': ['Asia', 'SY'],
    'Taiwan': ['Asia', 'TW'],
    'Tajikistan': ['Asia', 'TJ'],
    'Tanzania': ['Africa', 'TZ'],
    'Thailand': ['Asia', 'TH'],
    'Togo': ['Africa', 'TG'],
    'Tokelau': ['Oceania', 'TK'],
    'Tonga': ['Oceania', 'TO'],
    'Trinidad and Tobago': ['Americas', 'TT'],
    'Tunisia': ['Africa', 'TN'],
    'Turkey': ['Asia', 'TR'],
    'Turkmenistan': ['Asia', 'TM'],
    'Turks and Caicos Islands': ['Americas', 'TC'],
    'Tuvalu': ['Oceania', 'TV'],
    'Uganda': ['Africa', 'UG'],
    'Ukraine': ['Europe', 'UA'],
    'United Arab Emirates': ['Asia', 'AE'],
    'United Kingdom': ['Europe', 'GB'],
    'United States': ['Americas', 'US'],
    'United States Virgin Islands': ['Americas', 'VI'],
    'Uruguay': ['Americas', 'UY'],
    'Uzbekistan': ['Asia', 'UZ'],
    'Vanuatu': ['Oceania', 'VU'],
    'Vatican': ['Europe', 'VA'],
    'Venezuela': ['Americas', 'VE'],
    'Vietnam': ['Asia', 'VN'],
    'Wallis and Futuna': ['Oceania', 'WF'],
    'Western Sahara': ['Africa', 'EH'],
    'Yemen': ['Asia', 'YE'],
    'Zambia': ['Africa', 'ZM'],
    'Zimbabwe': ['Africa', 'ZW'],
}

# ==========================================================
# 1. CARGAR Y LIMPIAR EL DATASET
# ==========================================================
df = pd.read_csv('life-expectancy.csv')
df = df.rename(columns={'Life expectancy': 'Life_Expectancy'})
df = df[['Entity', 'Code', 'Year', 'Life_Expectancy']]

before = len(df)
df = df.dropna(subset=['Life_Expectancy'])
df = df.drop_duplicates(subset=['Entity', 'Year'])
print(f"Filas eliminadas por nulos/duplicados: {before - len(df)}")

# ==========================================================
# 2. SEPARAR REGIONES / MUNDO
# ==========================================================
regiones = ['World', 'Americas', 'Europe', 'Africa', 'Asia', 'Oceania']
df_reg = df[df['Entity'].isin(regiones)]
df_pivot = df_reg.pivot(index='Year', columns='Entity', values='Life_Expectancy').round(1).reset_index()
df_pivot = df_pivot.bfill().ffill()  # Cubrir huecos históricos

# ==========================================================
# 3. IDENTIFICAR PAÍSES REALES (excluyendo agregados)
# ==========================================================
# OWID mezcla en 'Entity' países reales con agregados regionales, continentes
# y grupos de ingreso. Filtrar solo por longitud de código deja fuera a
# Kosovo (código OWID_KOS) y cuela posibles falsos positivos.
AGGREGATE_ENTITIES = {
    'Americas', 'England and Wales', 'High-and-upper-middle-income countries',
    'Land-locked Developing Countries (LLDC)', 'Latin America and the Caribbean',
    'Least developed countries', 'Less developed regions',
    'Less developed regions, excluding China',
    'Less developed regions, excluding least developed countries',
    'Low-and-Lower-middle-income countries', 'Low-and-middle-income countries',
    'Middle-income countries', 'More developed regions', 'No income group available',
    'Northern America', 'Northern Ireland', 'Scotland',
    'Small Island Developing States (SIDS)',
    'Africa', 'Asia', 'Europe', 'High-income countries', 'Low-income countries',
    'Lower-middle-income countries', 'Oceania', 'Upper-middle-income countries', 'World',
    'USSR',
}

df_paises = df[df['Code'].notna() & (~df['Entity'].isin(AGGREGATE_ENTITIES))].copy()
df_paises['Entity'] = df_paises['Entity'].replace({'Micronesia (country)': 'Micronesia'})

entidades_unicas = sorted(df_paises['Entity'].unique().tolist())

# Continente/ISO2 desde el mapeo estático; si algún país nuevo no está
# mapeado, se marca como 'Otro' para no romper el pipeline.
continente_map = {ent: COUNTRY_MAPPING.get(ent, ['Otro', ''])[0] for ent in entidades_unicas}
iso2_map = {ent: COUNTRY_MAPPING.get(ent, ['Otro', ''])[1] for ent in entidades_unicas}

sin_mapeo = [e for e in entidades_unicas if e not in COUNTRY_MAPPING]
if sin_mapeo:
    print(f"Aviso: {len(sin_mapeo)} entidad(es) sin continente/ISO2 mapeado: {sin_mapeo}")

lista_paises = [
    {'nombre': ent, 'continente': continente_map[ent], 'iso2': iso2_map[ent]}
    for ent in entidades_unicas
]

# ==========================================================
# 4. SERIE HISTÓRICA POR AÑO (para el mapa y comparativas)
# ==========================================================
mapa_por_ano = {}
for year, group in df_paises.groupby('Year'):
    registros = group[['Entity', 'Code', 'Life_Expectancy']].round(1).to_dict(orient='records')
    for r in registros:
        r['Continente'] = continente_map.get(r['Entity'], 'Otro')
        r['ISO2'] = iso2_map.get(r['Entity'], '')
    mapa_por_ano[str(int(year))] = registros

# ==========================================================
# 5. RANGO DE AÑOS CON COBERTURA COMPLETA DE PAÍSES
# ==========================================================
total_paises = len(entidades_unicas)
anos_cobertura_completa = sorted(
    int(y) for y, registros in mapa_por_ano.items()
    if len(registros) >= 0.9 * total_paises
)

# ==========================================================
# 6. CONSTRUIR LA SALIDA
# ==========================================================
salida = {
    'datos_regionales': df_pivot.to_dict(orient='records'),
    'lista_paises': lista_paises,
    'mapa_por_ano': mapa_por_ano,
    'anos_disponibles': sorted(df_paises['Year'].unique().tolist()),
    'meta': {
        'total_paises': total_paises,
        'ano_min': int(df_paises['Year'].min()),
        'ano_max': int(df_paises['Year'].max()),
        'ano_cobertura_min': anos_cobertura_completa[0],
        'ano_cobertura_max': anos_cobertura_completa[-1],
        'fuente': 'Our World in Data - Life Expectancy',
    }
}

with open('data.js', 'w', encoding='utf-8') as f:
    f.write("const appData = " + json.dumps(salida, ensure_ascii=False) + ";")

print(f"¡Éxito! Archivo 'data.js' creado con la historia completa de {total_paises} países.")
print(f"Rango de años (países): {salida['meta']['ano_min']} - {salida['meta']['ano_max']}")
print(f"Cobertura completa (usada en los filtros del dashboard): {anos_cobertura_completa[0]} - {anos_cobertura_completa[-1]}")
