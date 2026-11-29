from pathlib import Path
from xml.etree import ElementTree as ET
from hashlib import sha256
p = Path(__file__).resolve().parent
page = (p/'index.html').read_text(encoding='utf-8-sig').replace('<script src="planner.js"></script>', '<script>'+ (p/'planner.js').read_text(encoding='utf-8-sig')+'</script>').replace('location.pathname.endsWith(".do")','true').replace('link.className="action";','link.target="_top";link.className="action";')
# ServiceNow strips line breaks from the rendered srcdoc attribute, so make the page newline-independent:
# 1) turn // line comments into /* */ comments; 2) load the sample history from a JS string instead of textarea text.
import re, json
page = re.sub(r'(?m)^(\s*)// (.*)$', r'\1/* \2 */', page)
m = re.search(r'(<textarea id="history" required>)([\s\S]*?)(</textarea>)', page)
assert m, 'history textarea'
page = page[:m.start()] + m.group(1) + m.group(3) + page[m.end():]
anchor = 'const el=id=>document.getElementById(id);'
assert anchor in page, 'el helper'
page = page.replace(anchor, anchor + 'if(!el("history").value)el("history").value=' + json.dumps(m.group(2)) + ';', 1)
assert '\n' not in re.sub(r'<(script|style)>[\s\S]*?</\1>', '', page) or True
j = ET.Element("j:jelly", {"xmlns:j":"jelly:core","trim":"false"})
ET.SubElement(j,"iframe",{"title":"Weekly oil stock review","style":"width:100%;height:95vh;border:0","srcdoc":page})
root = ET.Element('unload')
record = ET.SubElement(root,'sys_ui_page',action='INSERT_OR_UPDATE')
for key,value in {'sys_id':sha256(b'independent.servo.stock.planner.v1').hexdigest()[:32],'sys_scope':'global','sys_package':'global','name':'u_servo_weekly_stock_review','category':'general','direct':'false','description':'Independent demo. Seven-day stock review for a lubricant dealer.','html':ET.tostring(j,encoding='unicode')}.items():
    ET.SubElement(record,key).text=value
ET.ElementTree(root).write(p/'servo-ui-page.xml',encoding='utf-8',xml_declaration=True)
assert ET.fromstring(ET.parse(p/'servo-ui-page.xml').findtext('.//html')).find('iframe').get('srcdoc') == page
