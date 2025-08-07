import cx_Oracle
cx_Oracle.init_oracle_client(lib_dir=r"C:\Oracle\instantclient_21_11")
import xml.etree.ElementTree as ET
import xml.dom.minidom as minidom
import time
from database_credentials import dsn_tns, username, password
from query import get_data_query

print("   ____  __  __   ___    _____ _   ___     ___  _                         ")
print("  / ___| \ \/ /  / _ \  | ____| | | \ \   / / || |                        ")
print(" | |  _   \  /  | | | | |  _| | |_| |\ \ / /| || |_                       ")
print(" | |_| |  /  \  | |_| | | |___|  _  | \ V / |__   _|                      ")
print("  \____| /_/\_\  \___/  |_____|_| |_|  \_/     |_|                        ")
print("  _____ ____   ___  ____                                    _             ")
print(" |_   _|  _ \ / _ \| ___|    __ _  ___ _ __   ___ _ __ __ _| |_ ___  _ __ ")
print("   | | | |_) | | | |___ \   / _` |/ _ \ '_ \ / _ \ '__/ _` | __/ _ \| '__|")
print("   | | |  __/| |_| |___) | | (_| |  __/ | | |  __/ | | (_| | || (_) | |   ")
print("   |_| |_|    \___/|____/   \__, |\___|_| |_|\___|_|  \__,_|\__\___/|_|   ")
print("                            |___/                                          ")
print("v 1.0.0 Developed by Adrian Sokorski")
print("")


unique_reference = input("Enter Preparation number: ")
line_id_value = input("Enter LineId value: ")
extra_reference_value = input("Enter ExtraReference value: ")

connection = cx_Oracle.connect(user=username, password=password, dsn=dsn_tns)

cursor = connection.cursor()
cursor.execute(get_data_query.replace('queryprompt1', unique_reference))
query_result = cursor.fetchall()

root = ET.Element("WMSLines")

for row in query_result:
    wms_line = ET.Element("WMSLine")
    
    line_id = ET.SubElement(wms_line, "LineId")
    line_id.text = line_id_value

    extra_reference = ET.SubElement(wms_line, "ExtraReference")
    extra_reference.text = extra_reference_value
    
    stock = ET.SubElement(wms_line, "Stock")
    ET.SubElement(stock, "Item").text = str(row[1]) 
    ET.SubElement(stock, "ItemDescription").text = str(row[2])  
    ET.SubElement(stock, "QuantityPicked").text = str(row[3])
    ET.SubElement(stock, "Quantity").text = str(row[4])
    ET.SubElement(stock, "Uom").text = "EA"
    
    customs = ET.SubElement(wms_line, "Customs")
    ET.SubElement(customs, "CountryOfOrigin").text = str(row[5])
    ET.SubElement(customs, "PieceValue").text = str(row[6])
    ET.SubElement(customs, "LineValue").text = str(row[7])
    ET.SubElement(customs, "Currency").text = str(row[8])
    
    commercial_invoice = ET.SubElement(customs, "CommercialInvoice")
    ET.SubElement(commercial_invoice, "PieceValueNonBonded").text = str(row[9])
    ET.SubElement(commercial_invoice, "PieceValueBonded").text = str(row[10])
    
    measurements = ET.SubElement(wms_line, "Measurements")
    ET.SubElement(measurements, "NettWeight").text = str(row[11])
    ET.SubElement(measurements, "GrossWeight").text = str(row[12])
    ET.SubElement(measurements, "UnitOfWeight").text = "KG"
    
    root.append(wms_line)


tree = ET.ElementTree(root)
tree.write("TP05.xml")

#convestion to XML string
xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")

#to remove the <?xml version="1.0" ?> line
xml_str_lines = xml_str.split("\n")
formatted_xml_str = "\n".join(xml_str_lines[1:])

#write output as file
with open("TP05.xml", "w") as f:
    f.write(formatted_xml_str)

print("TP05 generated!")
time.sleep(3)

cursor.close()
connection.close()