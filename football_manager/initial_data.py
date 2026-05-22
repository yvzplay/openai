import random
import itertools


TEAMS = [
    {
        'name': 'Galatasaray',
        'short_name': 'GS',
        'primary_color': '#E8162B',
        'secondary_color': '#FFD700',
        'stadium': 'RAMS Park',
        'city': 'İstanbul',
        'reputation': 85,
        'transfer_budget': 50_000_000,
        'wage_budget': 800_000,
    },
    {
        'name': 'Fenerbahçe',
        'short_name': 'FB',
        'primary_color': '#003366',
        'secondary_color': '#FFD700',
        'stadium': 'Ülker Stadyumu',
        'city': 'İstanbul',
        'reputation': 83,
        'transfer_budget': 45_000_000,
        'wage_budget': 750_000,
    },
    {
        'name': 'Beşiktaş',
        'short_name': 'BJK',
        'primary_color': '#1a1a1a',
        'secondary_color': '#FFFFFF',
        'stadium': 'Tüpraş Stadyumu',
        'city': 'İstanbul',
        'reputation': 80,
        'transfer_budget': 30_000_000,
        'wage_budget': 600_000,
    },
    {
        'name': 'Trabzonspor',
        'short_name': 'TS',
        'primary_color': '#721422',
        'secondary_color': '#6CC0E8',
        'stadium': 'Papara Park',
        'city': 'Trabzon',
        'reputation': 72,
        'transfer_budget': 20_000_000,
        'wage_budget': 400_000,
    },
    {
        'name': 'Başakşehir FK',
        'short_name': 'IBFK',
        'primary_color': '#FF6600',
        'secondary_color': '#0000AA',
        'stadium': 'Başakşehir FSM Stadyumu',
        'city': 'İstanbul',
        'reputation': 68,
        'transfer_budget': 25_000_000,
        'wage_budget': 380_000,
    },
    {
        'name': 'Konyaspor',
        'short_name': 'KNY',
        'primary_color': '#005826',
        'secondary_color': '#FFFFFF',
        'stadium': 'Konya Büyükşehir Stadyumu',
        'city': 'Konya',
        'reputation': 55,
        'transfer_budget': 8_000_000,
        'wage_budget': 180_000,
    },
    {
        'name': 'Sivasspor',
        'short_name': 'SVS',
        'primary_color': '#CC0000',
        'secondary_color': '#FFD700',
        'stadium': 'Yeni 4 Eylül Stadyumu',
        'city': 'Sivas',
        'reputation': 52,
        'transfer_budget': 6_000_000,
        'wage_budget': 150_000,
    },
    {
        'name': 'Alanyaspor',
        'short_name': 'ALN',
        'primary_color': '#FF6600',
        'secondary_color': '#1a1a1a',
        'stadium': 'Bahçeşehir Okulları Stadyumu',
        'city': 'Alanya',
        'reputation': 53,
        'transfer_budget': 9_000_000,
        'wage_budget': 170_000,
    },
    {
        'name': 'Antalyaspor',
        'short_name': 'ANT',
        'primary_color': '#CC0000',
        'secondary_color': '#FFFFFF',
        'stadium': 'Antalya Stadyumu',
        'city': 'Antalya',
        'reputation': 50,
        'transfer_budget': 7_000_000,
        'wage_budget': 160_000,
    },
    {
        'name': 'Kasımpaşa',
        'short_name': 'KSP',
        'primary_color': '#004D99',
        'secondary_color': '#FFD700',
        'stadium': 'Recep Tayyip Erdoğan Stadyumu',
        'city': 'İstanbul',
        'reputation': 48,
        'transfer_budget': 5_000_000,
        'wage_budget': 130_000,
    },
]

# ─── PLAYER DATA ────────────────────────────────────────────────────────────────

PLAYERS_BY_TEAM = {
    'Galatasaray': [
        # GK
        {'name': 'Fernando Muslera', 'age': 37, 'nationality': 'Uruguay', 'position': 'GK',
         'pace': 52, 'shooting': 30, 'passing': 65, 'dribbling': 45, 'defending': 85, 'physical': 72,
         'market_value': 1_500_000, 'salary': 80_000, 'contract_years': 1, 'potential': 80},
        {'name': 'Günay Güvenç', 'age': 28, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 60, 'shooting': 28, 'passing': 60, 'dribbling': 42, 'defending': 76, 'physical': 70,
         'market_value': 4_000_000, 'salary': 35_000, 'contract_years': 3, 'potential': 78},
        # DEF
        {'name': 'Victor Nelsson', 'age': 26, 'nationality': 'Danimarka', 'position': 'CB',
         'pace': 68, 'shooting': 38, 'passing': 65, 'dribbling': 52, 'defending': 82, 'physical': 80,
         'market_value': 18_000_000, 'salary': 60_000, 'contract_years': 3, 'potential': 84},
        {'name': 'Abdülkerim Bardakcı', 'age': 26, 'nationality': 'Türkiye', 'position': 'CB',
         'pace': 72, 'shooting': 36, 'passing': 62, 'dribbling': 50, 'defending': 80, 'physical': 78,
         'market_value': 12_000_000, 'salary': 45_000, 'contract_years': 3, 'potential': 83},
        {'name': 'Sacha Boey', 'age': 24, 'nationality': 'Fransa', 'position': 'RB',
         'pace': 88, 'shooting': 60, 'passing': 72, 'dribbling': 78, 'defending': 75, 'physical': 72,
         'market_value': 22_000_000, 'salary': 55_000, 'contract_years': 2, 'potential': 85},
        {'name': 'Patrick van Aanholt', 'age': 33, 'nationality': 'Hollanda', 'position': 'LB',
         'pace': 78, 'shooting': 54, 'passing': 72, 'dribbling': 70, 'defending': 74, 'physical': 68,
         'market_value': 3_000_000, 'salary': 55_000, 'contract_years': 1, 'potential': 74},
        {'name': 'Ömer Bayram', 'age': 31, 'nationality': 'Türkiye', 'position': 'RB',
         'pace': 76, 'shooting': 52, 'passing': 68, 'dribbling': 70, 'defending': 72, 'physical': 70,
         'market_value': 4_000_000, 'salary': 30_000, 'contract_years': 2, 'potential': 72},
        {'name': 'Kaan Ayhan', 'age': 29, 'nationality': 'Türkiye', 'position': 'CB',
         'pace': 66, 'shooting': 40, 'passing': 64, 'dribbling': 55, 'defending': 78, 'physical': 80,
         'market_value': 8_000_000, 'salary': 40_000, 'contract_years': 2, 'potential': 79},
        # MID
        {'name': 'Lucas Torreira', 'age': 28, 'nationality': 'Uruguay', 'position': 'CDM',
         'pace': 65, 'shooting': 60, 'passing': 80, 'dribbling': 72, 'defending': 84, 'physical': 78,
         'market_value': 20_000_000, 'salary': 75_000, 'contract_years': 2, 'potential': 82},
        {'name': 'Nicolò Zaniolo', 'age': 25, 'nationality': 'İtalya', 'position': 'CM',
         'pace': 82, 'shooting': 78, 'passing': 80, 'dribbling': 82, 'defending': 58, 'physical': 76,
         'market_value': 25_000_000, 'salary': 80_000, 'contract_years': 3, 'potential': 84},
        {'name': 'Sergio Oliveira', 'age': 32, 'nationality': 'Portekiz', 'position': 'CM',
         'pace': 65, 'shooting': 68, 'passing': 82, 'dribbling': 72, 'defending': 72, 'physical': 74,
         'market_value': 5_000_000, 'salary': 55_000, 'contract_years': 2, 'potential': 74},
        {'name': 'Hamza Akman', 'age': 22, 'nationality': 'Türkiye', 'position': 'CDM',
         'pace': 70, 'shooting': 55, 'passing': 72, 'dribbling': 65, 'defending': 74, 'physical': 72,
         'market_value': 5_000_000, 'salary': 20_000, 'contract_years': 4, 'potential': 80},
        # ATT
        {'name': 'Dries Mertens', 'age': 37, 'nationality': 'Belçika', 'position': 'CAM',
         'pace': 72, 'shooting': 82, 'passing': 88, 'dribbling': 82, 'defending': 42, 'physical': 60,
         'market_value': 2_000_000, 'salary': 90_000, 'contract_years': 1, 'potential': 80},
        {'name': 'Barış Alper Yılmaz', 'age': 24, 'nationality': 'Türkiye', 'position': 'RW',
         'pace': 90, 'shooting': 78, 'passing': 75, 'dribbling': 85, 'defending': 52, 'physical': 68,
         'market_value': 20_000_000, 'salary': 50_000, 'contract_years': 3, 'potential': 84},
        {'name': 'Kerem Aktürkoğlu', 'age': 27, 'nationality': 'Türkiye', 'position': 'LW',
         'pace': 88, 'shooting': 76, 'passing': 78, 'dribbling': 88, 'defending': 48, 'physical': 66,
         'market_value': 22_000_000, 'salary': 55_000, 'contract_years': 3, 'potential': 84},
        {'name': 'Mauro Icardi', 'age': 31, 'nationality': 'Arjantin', 'position': 'ST',
         'pace': 72, 'shooting': 90, 'passing': 70, 'dribbling': 78, 'defending': 32, 'physical': 80,
         'market_value': 15_000_000, 'salary': 120_000, 'contract_years': 2, 'potential': 85},
        {'name': 'Yunus Akgün', 'age': 24, 'nationality': 'Türkiye', 'position': 'ST',
         'pace': 80, 'shooting': 74, 'passing': 70, 'dribbling': 80, 'defending': 38, 'physical': 70,
         'market_value': 10_000_000, 'salary': 35_000, 'contract_years': 3, 'potential': 82},
        {'name': 'Milot Rashica', 'age': 28, 'nationality': 'Kosova', 'position': 'LW',
         'pace': 86, 'shooting': 72, 'passing': 70, 'dribbling': 82, 'defending': 44, 'physical': 66,
         'market_value': 8_000_000, 'salary': 40_000, 'contract_years': 2, 'potential': 78},
        {'name': 'Davinson Sanchez', 'age': 28, 'nationality': 'Kolombiya', 'position': 'CB',
         'pace': 74, 'shooting': 38, 'passing': 62, 'dribbling': 50, 'defending': 82, 'physical': 82,
         'market_value': 10_000_000, 'salary': 65_000, 'contract_years': 2, 'potential': 82},
        {'name': 'Berk Gölen', 'age': 21, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 56, 'shooting': 25, 'passing': 55, 'dribbling': 38, 'defending': 65, 'physical': 62,
         'market_value': 1_500_000, 'salary': 10_000, 'contract_years': 3, 'potential': 74},
        {'name': 'Kazımcan Karataş', 'age': 22, 'nationality': 'Türkiye', 'position': 'ST',
         'pace': 76, 'shooting': 70, 'passing': 62, 'dribbling': 72, 'defending': 30, 'physical': 68,
         'market_value': 4_000_000, 'salary': 15_000, 'contract_years': 3, 'potential': 82},
        {'name': 'Aytaç Kara', 'age': 26, 'nationality': 'Türkiye', 'position': 'LB',
         'pace': 78, 'shooting': 50, 'passing': 68, 'dribbling': 65, 'defending': 72, 'physical': 68,
         'market_value': 5_000_000, 'salary': 22_000, 'contract_years': 2, 'potential': 74},
        {'name': 'Yusuf Demir', 'age': 21, 'nationality': 'Türkiye', 'position': 'CAM',
         'pace': 78, 'shooting': 68, 'passing': 72, 'dribbling': 82, 'defending': 40, 'physical': 58,
         'market_value': 8_000_000, 'salary': 20_000, 'contract_years': 3, 'potential': 84},
    ],

    'Fenerbahçe': [
        {'name': 'Dominik Livaković', 'age': 29, 'nationality': 'Hırvatistan', 'position': 'GK',
         'pace': 55, 'shooting': 30, 'passing': 68, 'dribbling': 48, 'defending': 86, 'physical': 72,
         'market_value': 15_000_000, 'salary': 65_000, 'contract_years': 3, 'potential': 86},
        {'name': 'Altay Bayındır', 'age': 26, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 60, 'shooting': 28, 'passing': 62, 'dribbling': 44, 'defending': 80, 'physical': 74,
         'market_value': 10_000_000, 'salary': 40_000, 'contract_years': 3, 'potential': 84},
        {'name': 'Rodrigo Becao', 'age': 27, 'nationality': 'Brezilya', 'position': 'CB',
         'pace': 70, 'shooting': 44, 'passing': 65, 'dribbling': 52, 'defending': 82, 'physical': 84,
         'market_value': 14_000_000, 'salary': 55_000, 'contract_years': 3, 'potential': 82},
        {'name': 'Bright Osayi-Samuel', 'age': 26, 'nationality': 'Nijerya', 'position': 'RB',
         'pace': 90, 'shooting': 58, 'passing': 68, 'dribbling': 80, 'defending': 68, 'physical': 72,
         'market_value': 12_000_000, 'salary': 45_000, 'contract_years': 3, 'potential': 80},
        {'name': 'Jayden Oosterwolde', 'age': 24, 'nationality': 'Hollanda', 'position': 'LB',
         'pace': 82, 'shooting': 55, 'passing': 72, 'dribbling': 72, 'defending': 72, 'physical': 74,
         'market_value': 10_000_000, 'salary': 40_000, 'contract_years': 3, 'potential': 82},
        {'name': 'Alexander Djiku', 'age': 29, 'nationality': 'Gana', 'position': 'CB',
         'pace': 68, 'shooting': 40, 'passing': 63, 'dribbling': 50, 'defending': 82, 'physical': 84,
         'market_value': 9_000_000, 'salary': 48_000, 'contract_years': 2, 'potential': 80},
        {'name': 'Samet Akaydın', 'age': 27, 'nationality': 'Türkiye', 'position': 'CB',
         'pace': 70, 'shooting': 38, 'passing': 62, 'dribbling': 50, 'defending': 78, 'physical': 80,
         'market_value': 7_000_000, 'salary': 32_000, 'contract_years': 3, 'potential': 80},
        {'name': 'Fred', 'age': 31, 'nationality': 'Brezilya', 'position': 'CDM',
         'pace': 75, 'shooting': 60, 'passing': 84, 'dribbling': 78, 'defending': 80, 'physical': 76,
         'market_value': 10_000_000, 'salary': 80_000, 'contract_years': 2, 'potential': 80},
        {'name': 'Sebastian Szymański', 'age': 24, 'nationality': 'Polonya', 'position': 'CM',
         'pace': 80, 'shooting': 72, 'passing': 84, 'dribbling': 82, 'defending': 58, 'physical': 70,
         'market_value': 22_000_000, 'salary': 60_000, 'contract_years': 3, 'potential': 84},
        {'name': 'İrfan Can Kahveci', 'age': 28, 'nationality': 'Türkiye', 'position': 'CM',
         'pace': 82, 'shooting': 74, 'passing': 80, 'dribbling': 80, 'defending': 60, 'physical': 70,
         'market_value': 10_000_000, 'salary': 45_000, 'contract_years': 2, 'potential': 80},
        {'name': 'İsmail Yüksek', 'age': 24, 'nationality': 'Türkiye', 'position': 'CDM',
         'pace': 74, 'shooting': 58, 'passing': 76, 'dribbling': 70, 'defending': 78, 'physical': 74,
         'market_value': 8_000_000, 'salary': 30_000, 'contract_years': 3, 'potential': 82},
        {'name': 'Dušan Tadić', 'age': 35, 'nationality': 'Sırbistan', 'position': 'CAM',
         'pace': 70, 'shooting': 76, 'passing': 88, 'dribbling': 82, 'defending': 46, 'physical': 62,
         'market_value': 4_000_000, 'salary': 70_000, 'contract_years': 2, 'potential': 78},
        {'name': 'Cengiz Ünder', 'age': 27, 'nationality': 'Türkiye', 'position': 'RW',
         'pace': 88, 'shooting': 76, 'passing': 74, 'dribbling': 86, 'defending': 46, 'physical': 66,
         'market_value': 18_000_000, 'salary': 55_000, 'contract_years': 3, 'potential': 82},
        {'name': 'Ryan Kent', 'age': 27, 'nationality': 'İngiltere', 'position': 'LW',
         'pace': 84, 'shooting': 68, 'passing': 70, 'dribbling': 82, 'defending': 46, 'physical': 70,
         'market_value': 10_000_000, 'salary': 48_000, 'contract_years': 2, 'potential': 78},
        {'name': 'Edin Džeko', 'age': 38, 'nationality': 'Bosna-Hersek', 'position': 'ST',
         'pace': 62, 'shooting': 84, 'passing': 72, 'dribbling': 70, 'defending': 32, 'physical': 80,
         'market_value': 2_000_000, 'salary': 75_000, 'contract_years': 1, 'potential': 78},
        {'name': 'Michy Batshuayi', 'age': 31, 'nationality': 'Belçika', 'position': 'ST',
         'pace': 78, 'shooting': 84, 'passing': 64, 'dribbling': 78, 'defending': 28, 'physical': 76,
         'market_value': 5_000_000, 'salary': 60_000, 'contract_years': 2, 'potential': 78},
        {'name': 'Serdar Dursun', 'age': 32, 'nationality': 'Türkiye', 'position': 'ST',
         'pace': 66, 'shooting': 78, 'passing': 62, 'dribbling': 66, 'defending': 32, 'physical': 78,
         'market_value': 4_000_000, 'salary': 30_000, 'contract_years': 2, 'potential': 74},
        {'name': 'Yusuf Sarı', 'age': 22, 'nationality': 'Türkiye', 'position': 'CM',
         'pace': 72, 'shooting': 60, 'passing': 74, 'dribbling': 70, 'defending': 66, 'physical': 68,
         'market_value': 5_000_000, 'salary': 18_000, 'contract_years': 3, 'potential': 80},
        {'name': 'Mert Müldür', 'age': 25, 'nationality': 'Türkiye', 'position': 'RB',
         'pace': 82, 'shooting': 55, 'passing': 70, 'dribbling': 72, 'defending': 72, 'physical': 70,
         'market_value': 8_000_000, 'salary': 30_000, 'contract_years': 3, 'potential': 78},
        {'name': 'Arda Güler', 'age': 20, 'nationality': 'Türkiye', 'position': 'CAM',
         'pace': 76, 'shooting': 72, 'passing': 82, 'dribbling': 86, 'defending': 40, 'physical': 60,
         'market_value': 35_000_000, 'salary': 45_000, 'contract_years': 4, 'potential': 92},
        {'name': 'Can Bartu Yıldırım', 'age': 21, 'nationality': 'Türkiye', 'position': 'LW',
         'pace': 80, 'shooting': 64, 'passing': 68, 'dribbling': 78, 'defending': 40, 'physical': 62,
         'market_value': 4_000_000, 'salary': 12_000, 'contract_years': 3, 'potential': 80},
        {'name': 'Gustavo Henrique', 'age': 30, 'nationality': 'Brezilya', 'position': 'CB',
         'pace': 66, 'shooting': 36, 'passing': 60, 'dribbling': 48, 'defending': 78, 'physical': 80,
         'market_value': 4_000_000, 'salary': 30_000, 'contract_years': 2, 'potential': 74},
    ],

    'Beşiktaş': [
        {'name': 'Mert Günok', 'age': 35, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 52, 'shooting': 28, 'passing': 64, 'dribbling': 42, 'defending': 84, 'physical': 70,
         'market_value': 2_000_000, 'salary': 50_000, 'contract_years': 1, 'potential': 80},
        {'name': 'Ersin Destanoğlu', 'age': 23, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 60, 'shooting': 26, 'passing': 62, 'dribbling': 44, 'defending': 78, 'physical': 70,
         'market_value': 8_000_000, 'salary': 35_000, 'contract_years': 3, 'potential': 84},
        {'name': 'Romain Saïss', 'age': 34, 'nationality': 'Fas', 'position': 'CB',
         'pace': 62, 'shooting': 48, 'passing': 72, 'dribbling': 54, 'defending': 82, 'physical': 82,
         'market_value': 2_500_000, 'salary': 45_000, 'contract_years': 1, 'potential': 78},
        {'name': 'Arthur Masuaku', 'age': 30, 'nationality': 'Fransa', 'position': 'LB',
         'pace': 80, 'shooting': 52, 'passing': 68, 'dribbling': 72, 'defending': 70, 'physical': 70,
         'market_value': 6_000_000, 'salary': 40_000, 'contract_years': 2, 'potential': 72},
        {'name': 'Valentin Rosier', 'age': 28, 'nationality': 'Fransa', 'position': 'RB',
         'pace': 84, 'shooting': 55, 'passing': 70, 'dribbling': 74, 'defending': 70, 'physical': 72,
         'market_value': 7_000_000, 'salary': 38_000, 'contract_years': 2, 'potential': 74},
        {'name': 'Gabriel Paulista', 'age': 33, 'nationality': 'İspanya', 'position': 'CB',
         'pace': 66, 'shooting': 42, 'passing': 62, 'dribbling': 50, 'defending': 80, 'physical': 82,
         'market_value': 3_000_000, 'salary': 42_000, 'contract_years': 2, 'potential': 76},
        {'name': 'Serdar Saatçı', 'age': 24, 'nationality': 'Türkiye', 'position': 'CB',
         'pace': 68, 'shooting': 36, 'passing': 60, 'dribbling': 48, 'defending': 76, 'physical': 78,
         'market_value': 5_000_000, 'salary': 22_000, 'contract_years': 3, 'potential': 80},
        {'name': 'Gedson Fernandes', 'age': 25, 'nationality': 'Portekiz', 'position': 'CM',
         'pace': 80, 'shooting': 64, 'passing': 80, 'dribbling': 80, 'defending': 64, 'physical': 74,
         'market_value': 14_000_000, 'salary': 55_000, 'contract_years': 3, 'potential': 82},
        {'name': 'Al-Musrati', 'age': 30, 'nationality': 'Libya', 'position': 'CDM',
         'pace': 68, 'shooting': 57, 'passing': 78, 'dribbling': 70, 'defending': 80, 'physical': 76,
         'market_value': 7_000_000, 'salary': 40_000, 'contract_years': 2, 'potential': 76},
        {'name': 'João Mário', 'age': 31, 'nationality': 'Portekiz', 'position': 'CM',
         'pace': 72, 'shooting': 68, 'passing': 82, 'dribbling': 80, 'defending': 62, 'physical': 70,
         'market_value': 5_000_000, 'salary': 55_000, 'contract_years': 2, 'potential': 76},
        {'name': 'Rachid Ghezzal', 'age': 29, 'nationality': 'Cezayir', 'position': 'RW',
         'pace': 84, 'shooting': 72, 'passing': 74, 'dribbling': 82, 'defending': 46, 'physical': 66,
         'market_value': 9_000_000, 'salary': 42_000, 'contract_years': 2, 'potential': 76},
        {'name': 'Milot Rashica', 'age': 27, 'nationality': 'Kosova', 'position': 'LW',
         'pace': 86, 'shooting': 70, 'passing': 70, 'dribbling': 82, 'defending': 44, 'physical': 66,
         'market_value': 7_000_000, 'salary': 38_000, 'contract_years': 2, 'potential': 76},
        {'name': 'Ciro Immobile', 'age': 34, 'nationality': 'İtalya', 'position': 'ST',
         'pace': 70, 'shooting': 88, 'passing': 70, 'dribbling': 72, 'defending': 28, 'physical': 74,
         'market_value': 5_000_000, 'salary': 90_000, 'contract_years': 2, 'potential': 80},
        {'name': 'Semih Kılıçsoy', 'age': 19, 'nationality': 'Türkiye', 'position': 'ST',
         'pace': 76, 'shooting': 78, 'passing': 70, 'dribbling': 80, 'defending': 30, 'physical': 68,
         'market_value': 15_000_000, 'salary': 25_000, 'contract_years': 4, 'potential': 88},
        {'name': 'Wout Weghorst', 'age': 32, 'nationality': 'Hollanda', 'position': 'ST',
         'pace': 68, 'shooting': 80, 'passing': 62, 'dribbling': 62, 'defending': 32, 'physical': 84,
         'market_value': 8_000_000, 'salary': 60_000, 'contract_years': 2, 'potential': 76},
        {'name': 'Emirhan İlkhan', 'age': 20, 'nationality': 'Türkiye', 'position': 'CDM',
         'pace': 72, 'shooting': 52, 'passing': 72, 'dribbling': 68, 'defending': 72, 'physical': 70,
         'market_value': 6_000_000, 'salary': 18_000, 'contract_years': 4, 'potential': 82},
        {'name': 'Ernest Muci', 'age': 22, 'nationality': 'Arnavutluk', 'position': 'LW',
         'pace': 84, 'shooting': 70, 'passing': 68, 'dribbling': 80, 'defending': 42, 'physical': 64,
         'market_value': 7_000_000, 'salary': 22_000, 'contract_years': 3, 'potential': 80},
        {'name': 'Can Bozdoğan', 'age': 24, 'nationality': 'Türkiye', 'position': 'CM',
         'pace': 74, 'shooting': 60, 'passing': 74, 'dribbling': 72, 'defending': 64, 'physical': 68,
         'market_value': 5_000_000, 'salary': 22_000, 'contract_years': 3, 'potential': 78},
        {'name': 'Necip Uysal', 'age': 32, 'nationality': 'Türkiye', 'position': 'CDM',
         'pace': 62, 'shooting': 55, 'passing': 74, 'dribbling': 65, 'defending': 76, 'physical': 74,
         'market_value': 3_000_000, 'salary': 30_000, 'contract_years': 2, 'potential': 72},
        {'name': 'Nathan Aké', 'age': 29, 'nationality': 'Hollanda', 'position': 'CB',
         'pace': 70, 'shooting': 40, 'passing': 64, 'dribbling': 52, 'defending': 80, 'physical': 80,
         'market_value': 7_000_000, 'salary': 55_000, 'contract_years': 2, 'potential': 80},
        {'name': 'Amir Rrahmani', 'age': 30, 'nationality': 'Kosova', 'position': 'CB',
         'pace': 68, 'shooting': 42, 'passing': 64, 'dribbling': 50, 'defending': 80, 'physical': 82,
         'market_value': 8_000_000, 'salary': 45_000, 'contract_years': 2, 'potential': 78},
    ],

    'Trabzonspor': [
        {'name': 'Uğurcan Çakır', 'age': 27, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 58, 'shooting': 30, 'passing': 66, 'dribbling': 46, 'defending': 84, 'physical': 74,
         'market_value': 12_000_000, 'salary': 50_000, 'contract_years': 3, 'potential': 86},
        {'name': 'Erce Kardeşler', 'age': 24, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 58, 'shooting': 26, 'passing': 58, 'dribbling': 40, 'defending': 72, 'physical': 68,
         'market_value': 3_000_000, 'salary': 15_000, 'contract_years': 3, 'potential': 78},
        {'name': 'Marc Bartra', 'age': 33, 'nationality': 'İspanya', 'position': 'CB',
         'pace': 64, 'shooting': 44, 'passing': 68, 'dribbling': 58, 'defending': 78, 'physical': 76,
         'market_value': 3_000_000, 'salary': 42_000, 'contract_years': 2, 'potential': 74},
        {'name': 'Ahmetcan Kaplan', 'age': 22, 'nationality': 'Türkiye', 'position': 'CB',
         'pace': 70, 'shooting': 38, 'passing': 62, 'dribbling': 50, 'defending': 76, 'physical': 78,
         'market_value': 8_000_000, 'salary': 25_000, 'contract_years': 4, 'potential': 84},
        {'name': 'Bruno Peres', 'age': 33, 'nationality': 'Brezilya', 'position': 'RB',
         'pace': 78, 'shooting': 56, 'passing': 68, 'dribbling': 72, 'defending': 70, 'physical': 70,
         'market_value': 2_000_000, 'salary': 30_000, 'contract_years': 1, 'potential': 70},
        {'name': 'Stefano Denswil', 'age': 30, 'nationality': 'Hollanda', 'position': 'CB',
         'pace': 65, 'shooting': 36, 'passing': 60, 'dribbling': 46, 'defending': 76, 'physical': 78,
         'market_value': 4_000_000, 'salary': 28_000, 'contract_years': 2, 'potential': 72},
        {'name': 'Dorukhan Toköz', 'age': 28, 'nationality': 'Türkiye', 'position': 'CDM',
         'pace': 68, 'shooting': 58, 'passing': 74, 'dribbling': 68, 'defending': 76, 'physical': 72,
         'market_value': 5_000_000, 'salary': 28_000, 'contract_years': 2, 'potential': 74},
        {'name': 'John Lundstram', 'age': 30, 'nationality': 'İngiltere', 'position': 'CM',
         'pace': 68, 'shooting': 62, 'passing': 76, 'dribbling': 68, 'defending': 72, 'physical': 76,
         'market_value': 5_000_000, 'salary': 35_000, 'contract_years': 2, 'potential': 72},
        {'name': 'Anastasios Bakasetas', 'age': 29, 'nationality': 'Yunanistan', 'position': 'CAM',
         'pace': 72, 'shooting': 74, 'passing': 78, 'dribbling': 74, 'defending': 52, 'physical': 68,
         'market_value': 7_000_000, 'salary': 35_000, 'contract_years': 2, 'potential': 74},
        {'name': 'Edin Višća', 'age': 33, 'nationality': 'Bosna-Hersek', 'position': 'RW',
         'pace': 78, 'shooting': 72, 'passing': 74, 'dribbling': 80, 'defending': 42, 'physical': 64,
         'market_value': 3_000_000, 'salary': 38_000, 'contract_years': 1, 'potential': 72},
        {'name': 'Sardar Azmoun', 'age': 29, 'nationality': 'İran', 'position': 'ST',
         'pace': 76, 'shooting': 82, 'passing': 68, 'dribbling': 74, 'defending': 30, 'physical': 74,
         'market_value': 10_000_000, 'salary': 50_000, 'contract_years': 3, 'potential': 80},
        {'name': 'Paul Onuachu', 'age': 29, 'nationality': 'Nijerya', 'position': 'ST',
         'pace': 66, 'shooting': 80, 'passing': 58, 'dribbling': 62, 'defending': 28, 'physical': 84,
         'market_value': 8_000_000, 'salary': 45_000, 'contract_years': 2, 'potential': 76},
        {'name': 'Berat Özdemir', 'age': 22, 'nationality': 'Türkiye', 'position': 'CDM',
         'pace': 68, 'shooting': 52, 'passing': 70, 'dribbling': 64, 'defending': 72, 'physical': 70,
         'market_value': 5_000_000, 'salary': 15_000, 'contract_years': 4, 'potential': 78},
        {'name': 'Manolis Siopis', 'age': 30, 'nationality': 'Yunanistan', 'position': 'CM',
         'pace': 66, 'shooting': 58, 'passing': 72, 'dribbling': 66, 'defending': 72, 'physical': 74,
         'market_value': 3_500_000, 'salary': 25_000, 'contract_years': 2, 'potential': 70},
        {'name': 'Flávio', 'age': 28, 'nationality': 'Portekiz', 'position': 'LB',
         'pace': 76, 'shooting': 50, 'passing': 68, 'dribbling': 66, 'defending': 70, 'physical': 68,
         'market_value': 4_000_000, 'salary': 28_000, 'contract_years': 2, 'potential': 72},
        {'name': 'Hüseyin Türkmen', 'age': 22, 'nationality': 'Türkiye', 'position': 'LW',
         'pace': 82, 'shooting': 65, 'passing': 65, 'dribbling': 78, 'defending': 40, 'physical': 62,
         'market_value': 4_000_000, 'salary': 14_000, 'contract_years': 3, 'potential': 78},
        {'name': 'Gervinho', 'age': 37, 'nationality': 'Fildişi Sahili', 'position': 'LW',
         'pace': 82, 'shooting': 68, 'passing': 68, 'dribbling': 82, 'defending': 38, 'physical': 62,
         'market_value': 500_000, 'salary': 30_000, 'contract_years': 1, 'potential': 68},
        {'name': 'Mustafa Eskihellaç', 'age': 23, 'nationality': 'Türkiye', 'position': 'RB',
         'pace': 74, 'shooting': 50, 'passing': 64, 'dribbling': 65, 'defending': 68, 'physical': 68,
         'market_value': 2_500_000, 'salary': 12_000, 'contract_years': 3, 'potential': 74},
        {'name': 'Okay Yokuşlu', 'age': 30, 'nationality': 'Türkiye', 'position': 'CDM',
         'pace': 66, 'shooting': 54, 'passing': 72, 'dribbling': 64, 'defending': 76, 'physical': 74,
         'market_value': 4_000_000, 'salary': 30_000, 'contract_years': 2, 'potential': 72},
    ],

    'Başakşehir FK': [
        {'name': 'Volkan Babacan', 'age': 36, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 50, 'shooting': 26, 'passing': 60, 'dribbling': 40, 'defending': 78, 'physical': 68,
         'market_value': 1_000_000, 'salary': 30_000, 'contract_years': 1, 'potential': 72},
        {'name': 'Mert Çetin', 'age': 27, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 58, 'shooting': 26, 'passing': 58, 'dribbling': 40, 'defending': 74, 'physical': 70,
         'market_value': 3_000_000, 'salary': 20_000, 'contract_years': 3, 'potential': 76},
        {'name': 'Rafael da Silva', 'age': 34, 'nationality': 'Brezilya', 'position': 'RB',
         'pace': 78, 'shooting': 54, 'passing': 68, 'dribbling': 72, 'defending': 72, 'physical': 68,
         'market_value': 1_500_000, 'salary': 35_000, 'contract_years': 1, 'potential': 68},
        {'name': 'İbrahim Meler', 'age': 23, 'nationality': 'Türkiye', 'position': 'CB',
         'pace': 68, 'shooting': 36, 'passing': 60, 'dribbling': 48, 'defending': 74, 'physical': 76,
         'market_value': 4_000_000, 'salary': 18_000, 'contract_years': 3, 'potential': 78},
        {'name': 'Gael Clichy', 'age': 38, 'nationality': 'Fransa', 'position': 'LB',
         'pace': 66, 'shooting': 48, 'passing': 68, 'dribbling': 66, 'defending': 72, 'physical': 64,
         'market_value': 500_000, 'salary': 25_000, 'contract_years': 1, 'potential': 66},
        {'name': 'Martin Škrtel', 'age': 39, 'nationality': 'Slovakya', 'position': 'CB',
         'pace': 60, 'shooting': 42, 'passing': 58, 'dribbling': 44, 'defending': 74, 'physical': 78,
         'market_value': 300_000, 'salary': 22_000, 'contract_years': 1, 'potential': 66},
        {'name': 'Berkay Özcan', 'age': 26, 'nationality': 'Almanya', 'position': 'CM',
         'pace': 72, 'shooting': 64, 'passing': 76, 'dribbling': 72, 'defending': 60, 'physical': 66,
         'market_value': 6_000_000, 'salary': 28_000, 'contract_years': 3, 'potential': 76},
        {'name': 'Tanguy Ndombele', 'age': 28, 'nationality': 'Fransa', 'position': 'CM',
         'pace': 74, 'shooting': 64, 'passing': 80, 'dribbling': 82, 'defending': 58, 'physical': 74,
         'market_value': 8_000_000, 'salary': 55_000, 'contract_years': 2, 'potential': 80},
        {'name': 'Deniz Türüç', 'age': 29, 'nationality': 'Türkiye', 'position': 'RW',
         'pace': 82, 'shooting': 70, 'passing': 72, 'dribbling': 80, 'defending': 44, 'physical': 64,
         'market_value': 5_000_000, 'salary': 28_000, 'contract_years': 2, 'potential': 72},
        {'name': 'Edin Višća', 'age': 34, 'nationality': 'Bosna-Hersek', 'position': 'CAM',
         'pace': 74, 'shooting': 70, 'passing': 74, 'dribbling': 78, 'defending': 40, 'physical': 62,
         'market_value': 1_500_000, 'salary': 32_000, 'contract_years': 1, 'potential': 68},
        {'name': 'Robinho', 'age': 23, 'nationality': 'Brezilya', 'position': 'LW',
         'pace': 80, 'shooting': 66, 'passing': 68, 'dribbling': 80, 'defending': 40, 'physical': 62,
         'market_value': 5_000_000, 'salary': 25_000, 'contract_years': 3, 'potential': 78},
        {'name': 'İrfan Can Eğribayat', 'age': 26, 'nationality': 'Türkiye', 'position': 'GK',
         'pace': 55, 'shooting': 24, 'passing': 56, 'dribbling': 38, 'defending': 76, 'physical': 70,
         'market_value': 5_000_000, 'salary': 22_000, 'contract_years': 3, 'potential': 80},
        {'name': 'Junior Caiçara', 'age': 34, 'nationality': 'Brezilya', 'position': 'RB',
         'pace': 74, 'shooting': 50, 'passing': 64, 'dribbling': 66, 'defending': 68, 'physical': 66,
         'market_value': 1_000_000, 'salary': 20_000, 'contract_years': 1, 'potential': 66},
        {'name': 'Jérémy Ménez', 'age': 36, 'nationality': 'Fransa', 'position': 'ST',
         'pace': 68, 'shooting': 72, 'passing': 68, 'dribbling': 76, 'defending': 30, 'physical': 62,
         'market_value': 500_000, 'salary': 28_000, 'contract_years': 1, 'potential': 66},
        {'name': 'Boupendza', 'age': 28, 'nationality': 'Gabon', 'position': 'ST',
         'pace': 74, 'shooting': 78, 'passing': 58, 'dribbling': 68, 'defending': 26, 'physical': 76,
         'market_value': 5_000_000, 'salary': 30_000, 'contract_years': 2, 'potential': 74},
        {'name': 'Emre Belözoğlu', 'age': 44, 'nationality': 'Türkiye', 'position': 'CDM',
         'pace': 54, 'shooting': 58, 'passing': 76, 'dribbling': 64, 'defending': 70, 'physical': 60,
         'market_value': 200_000, 'salary': 35_000, 'contract_years': 1, 'potential': 64},
        {'name': 'Hasan Ali Kaldırım', 'age': 32, 'nationality': 'Türkiye', 'position': 'LB',
         'pace': 76, 'shooting': 52, 'passing': 68, 'dribbling': 66, 'defending': 72, 'physical': 68,
         'market_value': 2_500_000, 'salary': 25_000, 'contract_years': 2, 'potential': 70},
        {'name': 'Alexandru Epureanu', 'age': 36, 'nationality': 'Moldova', 'position': 'CB',
         'pace': 58, 'shooting': 38, 'passing': 58, 'dribbling': 42, 'defending': 74, 'physical': 76,
         'market_value': 500_000, 'salary': 18_000, 'contract_years': 1, 'potential': 66},
        {'name': 'Serdar Kurtuluş', 'age': 24, 'nationality': 'Türkiye', 'position': 'CM',
         'pace': 70, 'shooting': 58, 'passing': 72, 'dribbling': 68, 'defending': 62, 'physical': 68,
         'market_value': 3_000_000, 'salary': 15_000, 'contract_years': 3, 'potential': 74},
        {'name': 'Fayçal Fajr', 'age': 33, 'nationality': 'Fas', 'position': 'CAM',
         'pace': 68, 'shooting': 64, 'passing': 76, 'dribbling': 72, 'defending': 48, 'physical': 60,
         'market_value': 1_500_000, 'salary': 28_000, 'contract_years': 1, 'potential': 68},
        {'name': 'Chidozie Awaziem', 'age': 28, 'nationality': 'Nijerya', 'position': 'CB',
         'pace': 70, 'shooting': 36, 'passing': 60, 'dribbling': 48, 'defending': 74, 'physical': 78,
         'market_value': 4_000_000, 'salary': 22_000, 'contract_years': 2, 'potential': 74},
    ],
}

# ─── GENERATE SQUADS FOR LOWER TEAMS ────────────────────────────────────────────

def _rand(base, var=8):
    return max(30, min(99, base + random.randint(-var, var)))


def _generate_squad(team_name, avg_overall):
    """Generate a 22-player squad for lower-reputation teams."""
    positions = [
        ('GK', 2), ('CB', 3), ('LB', 2), ('RB', 2),
        ('CDM', 2), ('CM', 3), ('CAM', 1), ('LW', 2), ('RW', 2), ('ST', 3),
    ]

    # Turkish first names & surnames
    first_names = ['Ahmet','Mehmet','Ali','Mustafa','Hasan','Burak','Serkan','Umut',
                   'Fatih','Volkan','Arda','Gökhan','Tolga','Can','Mert','Taner',
                   'Berk','Selçuk','Emre','Haluk','Oğuzhan','Kerem','Berkay','Yusuf',
                   'Erdal','Cengiz','Dorukhan','Alpay','Alper','İbrahim']
    last_names  = ['Yılmaz','Kaya','Demir','Şahin','Çelik','Yıldız','Arslan','Doğan',
                   'Aydın','Bulut','Korkmaz','Öztürk','Koç','Kurt','Güneş','Şimşek',
                   'Coşkun','Kaplan','Karahan','Aslan','Özgür','Akman','Tan','Bal',
                   'Turhan','Uysal','Özdemir','Çalışkan','Polat','Dinç']

    used_names = set()
    players = []

    for pos, count in positions:
        for _ in range(count):
            # stat spreads per position
            if pos == 'GK':
                pac = _rand(avg_overall - 18, 6)
                sht = _rand(28, 5)
                pas = _rand(avg_overall - 8, 6)
                drb = _rand(avg_overall - 20, 5)
                def_ = _rand(avg_overall + 3, 6)
                phy = _rand(avg_overall - 5, 6)
            elif pos in ('CB',):
                pac = _rand(avg_overall - 8, 7)
                sht = _rand(avg_overall - 12, 6)
                pas = _rand(avg_overall - 6, 7)
                drb = _rand(avg_overall - 12, 6)
                def_ = _rand(avg_overall + 8, 6)
                phy = _rand(avg_overall + 4, 6)
            elif pos in ('LB', 'RB'):
                pac = _rand(avg_overall + 2, 7)
                sht = _rand(avg_overall - 8, 6)
                pas = _rand(avg_overall - 4, 6)
                drb = _rand(avg_overall - 4, 6)
                def_ = _rand(avg_overall + 2, 6)
                phy = _rand(avg_overall - 2, 6)
            elif pos == 'CDM':
                pac = _rand(avg_overall - 4, 7)
                sht = _rand(avg_overall - 8, 6)
                pas = _rand(avg_overall + 2, 6)
                drb = _rand(avg_overall - 6, 6)
                def_ = _rand(avg_overall + 8, 6)
                phy = _rand(avg_overall + 2, 6)
            elif pos == 'CM':
                pac = _rand(avg_overall - 2, 7)
                sht = _rand(avg_overall - 4, 6)
                pas = _rand(avg_overall + 5, 6)
                drb = _rand(avg_overall, 6)
                def_ = _rand(avg_overall - 2, 6)
                phy = _rand(avg_overall - 2, 6)
            elif pos == 'CAM':
                pac = _rand(avg_overall, 7)
                sht = _rand(avg_overall + 2, 6)
                pas = _rand(avg_overall + 4, 6)
                drb = _rand(avg_overall + 4, 6)
                def_ = _rand(avg_overall - 14, 6)
                phy = _rand(avg_overall - 6, 6)
            elif pos in ('LW', 'RW'):
                pac = _rand(avg_overall + 8, 7)
                sht = _rand(avg_overall + 2, 6)
                pas = _rand(avg_overall, 6)
                drb = _rand(avg_overall + 6, 6)
                def_ = _rand(avg_overall - 16, 6)
                phy = _rand(avg_overall - 6, 6)
            else:  # ST
                pac = _rand(avg_overall + 4, 7)
                sht = _rand(avg_overall + 8, 6)
                pas = _rand(avg_overall - 6, 6)
                drb = _rand(avg_overall + 2, 6)
                def_ = _rand(avg_overall - 22, 6)
                phy = _rand(avg_overall + 2, 6)

            for _ in range(20):
                name = f"{random.choice(first_names)} {random.choice(last_names)}"
                if name not in used_names:
                    used_names.add(name)
                    break

            age = random.randint(19, 34)
            base_val = max(200_000, int((sum([pac, sht, pas, drb, def_, phy]) / 6 - 50) * 400_000))
            salary = max(5_000, int(base_val / 200))
            potential = min(99, max(pac, sht, pas, drb, def_, phy) + random.randint(0, 8))

            players.append({
                'name': name,
                'age': age,
                'nationality': 'Türkiye',
                'position': pos,
                'pace': pac, 'shooting': sht, 'passing': pas,
                'dribbling': drb, 'defending': def_, 'physical': phy,
                'market_value': base_val,
                'salary': salary,
                'contract_years': random.randint(1, 4),
                'potential': potential,
            })

    return players


# Fill remaining teams with generated players
for team_name, avg_ovr in [
    ('Konyaspor', 63), ('Sivasspor', 61), ('Alanyaspor', 63),
    ('Antalyaspor', 61), ('Kasımpaşa', 59),
]:
    PLAYERS_BY_TEAM[team_name] = _generate_squad(team_name, avg_ovr)


def get_initial_data():
    return {'teams': TEAMS, 'players_by_team': PLAYERS_BY_TEAM}


def generate_fixtures(team_ids):
    """Round-robin scheduler — each pair plays home & away."""
    n = len(team_ids)
    ids = list(team_ids)
    if n % 2:
        ids.append(None)  # bye

    half = len(ids) // 2
    rounds_first = []
    for r in range(len(ids) - 1):
        round_matches = []
        for i in range(half):
            h = ids[i]
            a = ids[len(ids) - 1 - i]
            if h is not None and a is not None:
                round_matches.append((h, a))
        rounds_first.append(round_matches)
        ids = [ids[0]] + [ids[-1]] + ids[1:-1]  # rotate

    # Second half: reverse home/away
    rounds_second = [[(a, h) for h, a in rnd] for rnd in rounds_first]

    all_rounds = rounds_first + rounds_second
    return all_rounds  # list of lists of (home_id, away_id)


def get_free_agents():
    """Return 30 free agent players with varied stats."""
    internationals = [
        ('Carlos Vela', 35, 'Meksika', 'LW', 74, 76, 78, 80, 40, 60),
        ('Kevin Mirallas', 37, 'Belçika', 'RW', 78, 70, 68, 78, 38, 60),
        ('Adnan Januzaj', 29, 'Belçika', 'CAM', 76, 68, 74, 80, 42, 60),
        ('Daniel Sturridge', 35, 'İngiltere', 'ST', 74, 78, 64, 74, 28, 68),
        ('Mario Balotelli', 34, 'İtalya', 'ST', 72, 80, 58, 68, 30, 78),
        ('Nacer Chadli', 34, 'Belçika', 'LW', 74, 68, 72, 74, 48, 64),
        ('Luuk de Jong', 34, 'Hollanda', 'ST', 64, 76, 62, 60, 32, 82),
        ('Henri Lansbury', 34, 'İngiltere', 'CM', 62, 56, 72, 64, 64, 68),
        ('Florin Andone', 31, 'Romanya', 'ST', 72, 72, 58, 68, 28, 70),
        ('Marcus Pedersen', 28, 'Norveç', 'RB', 80, 52, 66, 68, 68, 70),
        ('Aron Gunnarsson', 35, 'İzlanda', 'CDM', 60, 50, 66, 56, 72, 78),
        ('Gary Medel', 36, 'Şili', 'CDM', 62, 48, 66, 56, 76, 78),
        ('Mathieu Valbuena', 39, 'Fransa', 'CAM', 64, 66, 78, 74, 44, 54),
        ('Víctor Ruiz', 36, 'İspanya', 'CB', 62, 38, 62, 46, 74, 76),
        ('Diego Lugano', 43, 'Uruguay', 'CB', 56, 40, 60, 42, 72, 72),
        ('Robin van Persie', 41, 'Hollanda', 'ST', 62, 78, 66, 68, 28, 62),
        ('Dimitar Berbatov', 43, 'Bulgaristan', 'ST', 56, 76, 70, 72, 24, 60),
        ('Wesley Sneijder', 40, 'Hollanda', 'CAM', 56, 70, 82, 72, 42, 58),
        ('Hatem Ben Arfa', 37, 'Fransa', 'CAM', 68, 68, 72, 80, 36, 58),
        ('Eric Maxim Choupo-Moting', 35, 'Kamerun', 'ST', 70, 72, 62, 68, 32, 76),
        ('Joel Campbell', 32, 'Kosta Rika', 'RW', 78, 66, 70, 74, 44, 66),
        ('Emiliano Insua', 36, 'Arjantin', 'LB', 72, 50, 66, 62, 68, 64),
        ('José Fonte', 41, 'Portekiz', 'CB', 56, 38, 62, 44, 74, 76),
        ('Andre Schürrle', 34, 'Almanya', 'LW', 74, 68, 70, 72, 44, 68),
        ('Lukas Podolski', 39, 'Almanya', 'LW', 66, 76, 68, 68, 36, 66),
        ('Emre Çolak', 32, 'Türkiye', 'CM', 68, 60, 74, 68, 56, 62),
        ('Özer Hurmacı', 34, 'Türkiye', 'RW', 74, 64, 66, 72, 40, 60),
        ('Mehmet Topal', 38, 'Türkiye', 'CDM', 56, 50, 70, 56, 74, 68),
        ('Gökhan İnler', 40, 'İsviçre', 'CDM', 52, 54, 72, 58, 72, 68),
        ('Papa Alioune Ndiaye', 34, 'Senegal', 'CM', 70, 56, 68, 66, 66, 72),
    ]

    result = []
    for row in internationals:
        name, age, nat, pos, pac, sht, pas, drb, def_, phy = row
        base_val = max(100_000, int((sum([pac, sht, pas, drb, def_, phy]) / 6 - 50) * 200_000))
        result.append({
            'name': name, 'age': age, 'nationality': nat, 'position': pos,
            'pace': pac, 'shooting': sht, 'passing': pas, 'dribbling': drb,
            'defending': def_, 'physical': phy,
            'market_value': 0,
            'salary': max(5_000, int(base_val / 300)),
            'contract_years': 1,
            'potential': min(99, max(pac, sht, pas, drb, def_, phy) + 2),
        })
    return result
