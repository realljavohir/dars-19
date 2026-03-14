# gap = "BUGUN DRSGA KAM O`QUVCHI KELDI"
# gap = gap.capitalize()
# print(gap)

# gap = "Gap ismim odamboy"
# gap = gap.title()
# print(gap)

# gap = "Sulaymon 2-partda otiripti"
# natija = gap.find("2-partada")
# print(gap)

# gap = "IT-Park hazorasp"
# natija = gap.index("Park")
# print(gap)

# gap = "-Bugun-havo-juda-issiq-"
# gap = gap.strip("-")
# print(gap)

# gap = "-Bugun-havo-juda-issiq-"
# gap = gap.lstrip("-")
# print(gap)

# gap = "-Bugun-havo-juda-issiq-"
# gap = gap.rstrip("-")
# print(gap)

# gap = "@Bugun maktabda dars o`tilmadi%"
# gap = gap.strip("@" "%")
# print(gap)

# gap = "@Bugun 11 ta o`quvchi Darsga Qaynashdi@"
# gap = gap.replace("@", "-")
# gap = gap[0] + gap[1:].capitalize()
# print(gap)

gap = "Kecha Men Do`stim Bilan Maktbga Bordim"
gap = gap[0:10].capitalize() + gap[10:24].capitalize() + gap[24:].capitalize()
print(gap)