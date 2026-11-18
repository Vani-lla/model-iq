import xml.etree.ElementTree as ET


class XMLProcessor:
    def __init__(self, file_name):
        self.file_name = file_name
        self.root = None

    def read_xml(self):
        self.root = ET.parse(self.file_name).getroot()
        return self.root

    def write_xml(self, file_name):
        tree = ET.ElementTree(self.root)
        tree.write(file_name)
        return True

    def process_xml_data(self, file_name):
        root = self.read_xml()
        # Example modification: change all 'apple' to 'orange'
        for elem in root.iter('item'):
            if elem.text == 'apple':
                elem.text = 'orange'
        self.write_xml(file_name)
        return True

    def find_element(self, element_name):
        return self.root.findall(element_name)
