import re
from lib import *
from u12 import U
from u34 import U3,U4
U[3]=U3; U[4]=U4
# extra Unit 1 class-test answers
U[1]['short']+= [
("What is the role of the Guru in the Guru-Shishya tradition?","The guru is a <b>mentor and character-builder</b>, not just an instructor. He guides the shishya through personalised, residential (gurukula) teaching, passes on both theory (vidya) and practical skill by observation and practice (sadhana), judges the student's inner readiness, builds ethical virtues and helps experiential realisation (vijnana), keeping knowledge accurate and morally responsible."),
("Why was the oral tradition important for preserving knowledge?","Scholars built a 'library in the mind': patha recitation, pitch accents and a four-point reference (sutra, karika) kept texts exact. Groups of scholars checked each other, so errors were caught at once. Because the texts lived in people, they survived fire, decay and loss of manuscripts for millennia."),
("Explain the relationship between knowledge and values in IKS.","Knowledge is never value-neutral. It is guided by <b>Dharma</b> and must promote the welfare of all beings (<i>Sarve bhavantu sukhinah</i>). The Mahabharata shows that knowledge without ethics leads to destruction, while value-integrated knowledge gives social stability, sustainability and fulfilment."),
]
U[1]['long']+= [
("Explain the key features of IKS and discuss their relevance in contemporary society. <i>(class test)</i>","""<b>Features:</b>
<ul><li><b>Pluralism</b> &mdash; many paths to truth (anekantavada); debate between Nyaya, Vaisheshika, Samkhya, Vedanta, Buddhism, Jainism, Charvaka.</li><li><b>Holistic</b> &mdash; science, maths, language, ethics and spirituality together; Prakriti and Purusha linked.</li><li><b>Oneness</b> (ekatvabuddhi) &mdash; Atman interconnected with Brahman.</li><li><b>Dharma and Moksha</b> &mdash; Artha and Kama regulated by dharma.</li><li><b>Harmony with nature</b> &mdash; cyclic time, ecological balance.</li></ul>
<b>Relevance today:</b>
<ul><li><b>Sustainability:</b> organic farming, conservation.</li><li><b>Healthcare:</b> preventive Yoga and Ayurveda.</li><li><b>Ethical AI/technology:</b> dharma as a moral framework.</li><li><b>Education (NEP 2020):</b> critical thinking, character, multidisciplinary learning.</li></ul>"""),
("Compare the Guru-Shishya system with the modern education system. <i>(class test)</i>","""<table><tr><th>Point</th><th>Guru-Shishya</th><th>Modern</th></tr>
<tr><td>Aim</td><td>Self-development, character, moksha</td><td>Degree, employability, skills</td></tr>
<tr><td>Setting</td><td>Residential gurukula in nature</td><td>Classroom, campus, digital</td></tr>
<tr><td>Bond</td><td>Lifelong, personal mentoring</td><td>Professional, fixed hours, many teachers</td></tr>
<tr><td>Method</td><td>Oral, apprenticeship, dialogue (shravana-manana-nididhyasana)</td><td>Textbooks, lectures, written exams</td></tr>
<tr><td>Access</td><td>Personal, community-supported, small scale</td><td>Mass, standardised, global reach</td></tr></table>
<b>Strengths:</b> Gurukula &mdash; values, resilience, concentration, self-reliance. Modern &mdash; democratic access, standard evaluation, global collaboration, research. <b>Synthesis:</b> NEP 2020 blends mentoring and ethics with digital tools."""),
]
names={1:'From Harappa to Today',2:'How India Knows',3:'The Sacred Libraries of India',4:'Learning in Ancient India'}
for n,d in U.items():
    b=call('How to use this sheet','Cover the answer key and attempt the <b>12 MCQs</b>. Then read the <b>model short answers</b> (3 marks) and rewrite two of the <b>long answers</b> (8 marks) from memory, using the same headings.')
    b+=sec('Part A &mdash; MCQs')
    for i,(q,opts,a,e) in enumerate(d['mcq'],1):
        b+='<div class="q">%d. %s</div><div class="opts">%s</div>'%(i,q,''.join('<div>(%s) %s</div>'%('abcd'[j],x) for j,x in enumerate(opts)))
    b+=sub('Answer key')
    b+=tbl(['Q','Ans','Why'],[[str(i),'<b>%s</b>'%'abcd'[a],e] for i,(q,o,a,e) in enumerate(d['mcq'],1)],['6%','8%','86%'])
    b+=sec('Part B &mdash; Short answers (3 marks)')
    for i,(q,a) in enumerate(d['short'],1):
        b+=call('S%d &nbsp; %s'%(i,q),a)
    b+=sec('Part C &mdash; Long answers (8 marks)')
    for i,(q,a) in enumerate(d['long'],1):
        b+='<div class="long"><div class="q" style="margin-top:0">L%d. %s</div>%s</div>'%(i,q,a.replace('<br>\n','<br>'))
    open('p%d.html'%n,'w').write(page('Unit %d Practice: %s'%(n,names[n]),'12 MCQs &bull; model short answers &bull; model long answers &mdash; '+d['title'],b))
