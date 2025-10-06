import locale
import pdfquery

#set the locale to understand numeric notation
locale.setlocale(locale.LC_ALL, 'da_DK')

#read the PDF
pdf = pdfquery.PDFQuery('eksport.pdf')
pdf.load()

# Use CSS-like selectors to locate the elements
text_elements = pdf.pq('LTTextLineHorizontal:in_bbox("0, 0, 561, 652")')

# Extract the text from the elements
text = [t.text for t in text_elements]

mid = len(text) // 2

descriptor = text[:mid]

for i, name in enumerate(descriptor):
    descriptor[i] = name[11:].replace("Betalingsservice ", "").replace("Dankort-køb ","")

amount = text[mid:]

posts = dict(zip(descriptor, amount))

for key, value in posts.items():
    print(f"{key}: {value}")

# #convert the pdf to XML
# root = pdf.tree.getroot()
# print(root.tag)

# #Get descriptions
# for child in root[0][6]:
    # print(child.text)

# #get amounts 
# for child in root[0][8]:
    # print(child.text)
    
# posts = [child.text for child in root[0][8]]
# print(posts)

# #convert amount strings to float using correct numeric.
# number = locale.atof(posts[1])
# print(number)
    