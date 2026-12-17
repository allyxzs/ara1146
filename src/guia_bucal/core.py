"""ARA 1146 core: plain-language oral-health guide (education, not diagnosis)."""
DATA = {
 "topics": {
  "brushing": {
   "urgency": 1,
   "en": {
    "title": "Brushing well",
    "plain": "Brush twice a day for two minutes with a soft brush and fluoride toothpaste. Small gentle circles, every side of every tooth. Spit, but do not rinse with lots of water, so the fluoride keeps working.",
    "steps": [
     "Soft brush, pea-sized fluoride toothpaste",
     "Two minutes, four quadrants of 30 seconds",
     "Gentle pressure — let the bristles do the work",
     "Replace the brush every 3 months or when bristles splay"
    ]
   },
   "pt": {
    "title": "Escovar bem",
    "plain": "Escove duas vezes ao dia por dois minutos, com escova macia e pasta com flúor. Círculos pequenos e suaves, todos os lados de cada dente. Cuspa, mas não enxágue com muita água, para o flúor continuar agindo.",
    "steps": [
     "Escova macia, pasta com flúor do tamanho de uma ervilha",
     "Dois minutos, quatro quadrantes de 30 segundos",
     "Pressão suave — deixe as cerdas trabalharem",
     "Troque a escova a cada 3 meses ou quando as cerdas abrirem"
    ]
   },
   "es": {
    "title": "Cepillarse bien",
    "plain": "Cepíllate dos veces al día durante dos minutos, con cepillo suave y pasta con flúor. Círculos pequeños y suaves, todos los lados de cada diente. Escupe, pero no enjuagues con mucha agua, para que el flúor siga actuando.",
    "steps": [
     "Cepillo suave, pasta con flúor del tamaño de un guisante",
     "Dos minutos, cuatro cuadrantes de 30 segundos",
     "Presión suave — deja que las cerdas trabajen",
     "Cambia el cepillo cada 3 meses o cuando las cerdas se abran"
    ]
   }
  },
  "flossing": {
   "urgency": 1,
   "en": {
    "title": "Flossing without drama",
    "plain": "Floss once a day to clean where the brush cannot reach. Slide gently, curve the floss in a C around each tooth, and use a clean section as you go.",
    "steps": [
     "About 40 cm of floss, wrapped on your fingers",
     "Gentle C-curve against each tooth side",
     "Never snap it into the gum",
     "Bleeding at first is common; if it persists beyond a week or two, tell your dentist"
    ]
   },
   "pt": {
    "title": "Fio dental sem drama",
    "plain": "Use fio dental uma vez ao dia para limpar onde a escova não alcança. Deslize com suavidade, curve o fio em C ao redor de cada dente e use um trecho limpo a cada vez.",
    "steps": [
     "Cerca de 40 cm de fio, enrolado nos dedos",
     "Curva em C suave contra cada lado do dente",
     "Nunca force contra a gengiva",
     "Sangrar no começo é comum; se persistir por mais de uma ou duas semanas, conte ao dentista"
    ]
   },
   "es": {
    "title": "Hilo dental sin drama",
    "plain": "Usa hilo dental una vez al día para limpiar donde el cepillo no llega. Desliza con suavidad, curva el hilo en C alrededor de cada diente y usa un tramo limpio cada vez.",
    "steps": [
     "Unos 40 cm de hilo, enrollado en los dedos",
     "Curva en C suave contra cada lado del diente",
     "Nunca lo fuerces contra la encía",
     "Sangrar al principio es común; si persiste más de una o dos semanas, cuéntaselo a tu dentista"
    ]
   }
  },
  "bleeding_gums": {
   "urgency": 2,
   "en": {
    "title": "Bleeding gums",
    "plain": "Gums that bleed when you brush or floss are often irritated by plaque. Keep cleaning gently every day — stopping usually makes it worse — and book a dental check if it lasts more than a week or two.",
    "steps": [
     "Keep brushing and flossing gently, do not stop",
     "Check your technique: soft brush, no scrubbing",
     "Note when it happens and for how long",
     "See a dentist if it persists, or with pain, swelling or bad taste"
    ]
   },
   "pt": {
    "title": "Gengiva que sangra",
    "plain": "Gengiva que sangra ao escovar ou passar fio geralmente está irritada por placa. Continue limpando com suavidade todo dia — parar costuma piorar — e marque uma avaliação se durar mais de uma ou duas semanas.",
    "steps": [
     "Continue escovando e usando fio com suavidade, não pare",
     "Confira a técnica: escova macia, sem esfregar",
     "Anote quando acontece e por quanto tempo",
     "Procure um dentista se persistir, ou com dor, inchaço ou gosto ruim"
    ]
   },
   "es": {
    "title": "Encías que sangran",
    "plain": "Las encías que sangran al cepillarte o usar hilo suelen estar irritadas por la placa. Sigue limpiando con suavidad cada día — parar suele empeorarlo — y pide una revisión si dura más de una o dos semanas.",
    "steps": [
     "Sigue cepillándote y usando hilo con suavidad, no pares",
     "Revisa tu técnica: cepillo suave, sin frotar",
     "Anota cuándo ocurre y por cuánto tiempo",
     "Acude a un dentista si persiste, o con dolor, hinchazón o mal sabor"
    ]
   }
  },
  "sensitivity": {
   "urgency": 2,
   "en": {
    "title": "Sensitive teeth",
    "plain": "A short zing with cold or sweet things can come from exposed roots, worn enamel or a small cavity. Sensitivity toothpaste and gentle brushing may help, but only an exam can find the cause.",
    "steps": [
     "Use toothpaste for sensitivity for a few weeks",
     "Soft brush, gentle pressure, avoid acidic drinks",
     "Note which tooth and what triggers it",
     "See a dentist if it lingers, throbs or wakes you at night"
    ]
   },
   "pt": {
    "title": "Dentes sensíveis",
    "plain": "Aquela fisgada curta com frio ou doce pode vir de raiz exposta, esmalte gasto ou uma cárie pequena. Pasta para sensibilidade e escovação suave podem ajudar, mas só um exame encontra a causa.",
    "steps": [
     "Use pasta para sensibilidade por algumas semanas",
     "Escova macia, pressão suave, evite bebidas ácidas",
     "Anote qual dente e o que dispara",
     "Procure um dentista se demorar a passar, latejar ou acordar você à noite"
    ]
   },
   "es": {
    "title": "Dientes sensibles",
    "plain": "Ese pinchazo corto con frío o dulce puede venir de raíces expuestas, esmalte desgastado o una caries pequeña. La pasta para sensibilidad y un cepillado suave pueden ayudar, pero solo un examen encuentra la causa.",
    "steps": [
     "Usa pasta para sensibilidad durante unas semanas",
     "Cepillo suave, presión suave, evita bebidas ácidas",
     "Anota qué diente y qué lo dispara",
     "Acude a un dentista si tarda en pasar, late o te despierta de noche"
    ]
   }
  },
  "tooth_pain": {
   "urgency": 3,
   "en": {
    "title": "Tooth pain",
    "plain": "Pain is a signal, not a diagnosis — this guide cannot tell you why a tooth hurts. Note where, since when and what makes it better or worse, and see a dentist promptly, especially with swelling, fever or trauma.",
    "steps": [
     "Write down location, start date and triggers",
     "Avoid chewing on that side; keep the area clean",
     "Do not place aspirin on the gum",
     "Swelling, fever, trauma or trouble swallowing: urgent dental/medical care"
    ]
   },
   "pt": {
    "title": "Dor de dente",
    "plain": "Dor é um sinal, não um diagnóstico — este guia não pode dizer por que um dente dói. Anote onde, desde quando e o que melhora ou piora, e procure um dentista prontamente, sobretudo com inchaço, febre ou trauma.",
    "steps": [
     "Anote local, data de início e gatilhos",
     "Evite mastigar desse lado; mantenha a área limpa",
     "Não coloque aspirina na gengiva",
     "Inchaço, febre, trauma ou dificuldade para engolir: atendimento urgente"
    ]
   },
   "es": {
    "title": "Dolor de muela",
    "plain": "El dolor es una señal, no un diagnóstico — esta guía no puede decirte por qué duele un diente. Anota dónde, desde cuándo y qué lo mejora o empeora, y acude pronto a un dentista, sobre todo con hinchazón, fiebre o trauma.",
    "steps": [
     "Anota lugar, fecha de inicio y desencadenantes",
     "Evita masticar de ese lado; mantén la zona limpia",
     "No pongas aspirina en la encía",
     "Hinchazón, fiebre, trauma o dificultad para tragar: atención urgente"
    ]
   }
  },
  "children": {
   "urgency": 1,
   "en": {
    "title": "Children's teeth",
    "plain": "Baby teeth matter: they hold space and help speech and eating. Brush twice a day with fluoride toothpaste in the amount your dentist recommends for the age, and supervise until your child can tie their shoes well.",
    "steps": [
     "Rice-grain to pea-sized fluoride toothpaste, by age",
     "Brush for your child, then let them practice",
     "Limit sugary drinks and sticky snacks",
     "First dental visit early; ask about fluoride and sealants"
    ]
   },
   "pt": {
    "title": "Dentes das crianças",
    "plain": "Dentes de leite importam: guardam espaço e ajudam na fala e na alimentação. Escove duas vezes ao dia com pasta com flúor na quantidade que o dentista recomendar para a idade, e supervisione até a criança amarrar bem os sapatos.",
    "steps": [
     "Pasta com flúor de um grão de arroz a uma ervilha, conforme a idade",
     "Escove pela criança e depois deixe ela praticar",
     "Limite bebidas açucaradas e lanches grudentos",
     "Primeira visita ao dentista cedo; pergunte sobre flúor e selantes"
    ]
   },
   "es": {
    "title": "Dientes de los niños",
    "plain": "Los dientes de leche importan: guardan espacio y ayudan a hablar y comer. Cepilla dos veces al día con pasta con flúor en la cantidad que el dentista recomiende para la edad, y supervisa hasta que el niño se ate bien los zapatos.",
    "steps": [
     "Pasta con flúor de un grano de arroz a un guisante, según la edad",
     "Cepilla por tu hijo y luego déjalo practicar",
     "Limita bebidas azucaradas y snacks pegajosos",
     "Primera visita al dentista temprano; pregunta por flúor y sellantes"
    ]
   }
  },
  "braces": {
   "urgency": 1,
   "en": {
    "title": "Braces and aligners",
    "plain": "Brackets and wires trap food, so cleaning takes longer: brush after meals, use interdental brushes or a floss threader, and keep aligners clean and worn as instructed.",
    "steps": [
     "Brush after meals, around every bracket",
     "Interdental brush or floss threader daily",
     "Avoid very hard or sticky foods with fixed braces",
     "Broken wire or sore that does not heal: call your orthodontist"
    ]
   },
   "pt": {
    "title": "Aparelho e alinhadores",
    "plain": "Bráquetes e fios prendem comida, então a limpeza demora mais: escove após as refeições, use escova interdental ou passa-fio, e mantenha alinhadores limpos e usados como orientado.",
    "steps": [
     "Escove após as refeições, ao redor de cada bráquete",
     "Escova interdental ou passa-fio todo dia",
     "Evite alimentos muito duros ou grudentos com aparelho fixo",
     "Fio quebrado ou ferida que não cicatriza: ligue para o ortodontista"
    ]
   },
   "es": {
    "title": "Brackets y alineadores",
    "plain": "Los brackets y alambres atrapan comida, así que la limpieza lleva más tiempo: cepíllate tras las comidas, usa cepillos interdentales o enhebrador de hilo, y mantén los alineadores limpios y usados como se indicó.",
    "steps": [
     "Cepíllate tras las comidas, alrededor de cada bracket",
     "Cepillo interdental o enhebrador de hilo a diario",
     "Evita alimentos muy duros o pegajosos con brackets fijos",
     "Alambre roto o herida que no sana: llama a tu ortodoncista"
    ]
   }
  },
  "dry_mouth": {
   "urgency": 2,
   "en": {
    "title": "Dry mouth",
    "plain": "Saliva protects your teeth. A persistently dry mouth raises cavity risk and can come from medicines or health conditions — mention it to your dentist and doctor rather than just living with it.",
    "steps": [
     "Sip water often; sugar-free gum can help saliva",
     "Avoid alcohol-based mouthwash if it stings",
     "Extra care with fluoride toothpaste",
     "Tell your dentist/doctor, especially if it is new"
    ]
   },
   "pt": {
    "title": "Boca seca",
    "plain": "A saliva protege seus dentes. Boca seca persistente aumenta o risco de cárie e pode vir de medicamentos ou condições de saúde — conte ao dentista e ao médico em vez de só conviver com isso.",
    "steps": [
     "Beba água com frequência; chiclete sem açúcar ajuda a saliva",
     "Evite enxaguante com álcool se arder",
     "Cuidado redobrado com pasta com flúor",
     "Conte ao dentista/médico, sobretudo se for novo"
    ]
   },
   "es": {
    "title": "Boca seca",
    "plain": "La saliva protege tus dientes. La boca seca persistente aumenta el riesgo de caries y puede venir de medicamentos o condiciones de salud — cuéntaselo a tu dentista y médico en vez de solo convivir con ello.",
    "steps": [
     "Bebe agua a menudo; el chicle sin azúcar ayuda a la saliva",
     "Evita enjuague con alcohol si arde",
     "Cuidado extra con pasta con flúor",
     "Cuéntaselo a tu dentista/médico, sobre todo si es nuevo"
    ]
   }
  },
  "checkup": {
   "urgency": 1,
   "en": {
    "title": "Dental checkups",
    "plain": "Regular checkups catch small problems while they are small. How often depends on your risk — your dentist sets the interval. Bring your notes, medicine list and questions.",
    "steps": [
     "Bring notes of symptoms and when they happen",
     "List medicines and allergies",
     "Ask about fluoride, sealants and your recall interval",
     "Do not wait for pain to book"
    ]
   },
   "pt": {
    "title": "Consultas de rotina",
    "plain": "Consultas regulares pegam problemas pequenos enquanto são pequenos. A frequência depende do seu risco — o dentista define o intervalo. Leve anotações, lista de medicamentos e perguntas.",
    "steps": [
     "Leve anotações de sintomas e quando acontecem",
     "Liste medicamentos e alergias",
     "Pergunte sobre flúor, selantes e seu intervalo de retorno",
     "Não espere a dor para marcar"
    ]
   },
   "es": {
    "title": "Revisiones dentales",
    "plain": "Las revisiones regulares detectan problemas pequeños mientras son pequeños. La frecuencia depende de tu riesgo — el dentista define el intervalo. Lleva tus notas, lista de medicamentos y preguntas.",
    "steps": [
     "Lleva notas de síntomas y cuándo ocurren",
     "Lista medicamentos y alergias",
     "Pregunta por flúor, sellantes y tu intervalo de retorno",
     "No esperes al dolor para pedir cita"
    ]
   }
  },
  "fluoride": {
   "urgency": 1,
   "en": {
    "title": "Fluoride, simply",
    "plain": "Fluoride helps enamel resist acid and repair early damage. Fluoride toothpaste twice a day is the everyday base; extra fluoride is a decision to make with your dentist, especially for children.",
    "steps": [
     "Fluoride toothpaste twice a day, spit do not rinse much",
     "Check the label for fluoride content",
     "Children: amount by age, supervised",
     "Ask your dentist before supplements"
    ]
   },
   "pt": {
    "title": "Flúor, em linguagem simples",
    "plain": "O flúor ajuda o esmalte a resistir ao ácido e a reparar danos iniciais. Pasta com flúor duas vezes ao dia é a base diária; flúor extra é decisão para tomar com o dentista, sobretudo para crianças.",
    "steps": [
     "Pasta com flúor duas vezes ao dia, cuspa sem enxaguar muito",
     "Confira o flúor no rótulo",
     "Crianças: quantidade por idade, com supervisão",
     "Pergunte ao dentista antes de suplementos"
    ]
   },
   "es": {
    "title": "Flúor, en lenguaje simple",
    "plain": "El flúor ayuda al esmalte a resistir el ácido y reparar daños tempranos. La pasta con flúor dos veces al día es la base diaria; el flúor extra es una decisión para tomar con tu dentista, sobre todo en niños.",
    "steps": [
     "Pasta con flúor dos veces al día, escupe sin enjuagar mucho",
     "Revisa el flúor en la etiqueta",
     "Niños: cantidad por edad, con supervisión",
     "Pregunta a tu dentista antes de suplementos"
    ]
   }
  }
 },
 "questions": {
  "en": [
   "What is causing this, and how sure are we?",
   "What are my options, pros and cons?",
   "What happens if we wait?",
   "How do I care for it at home?",
   "When should I come back, and what warning signs matter?"
  ],
  "pt": [
   "O que está causando isso, e com que certeza?",
   "Quais são minhas opções, prós e contras?",
   "O que acontece se esperarmos?",
   "Como cuido disso em casa?",
   "Quando devo voltar, e quais sinais de alerta importam?"
  ],
  "es": [
   "¿Qué está causando esto, y con qué certeza?",
   "¿Cuáles son mis opciones, pros y contras?",
   "¿Qué pasa si esperamos?",
   "¿Cómo lo cuido en casa?",
   "¿Cuándo debo volver, y qué señales de alerta importan?"
  ]
 },
 "disclaimer": {
  "en": "Plain-language education only — not medical advice or a diagnosis. Pain, swelling, fever, trauma or bleeding that does not stop: see a dentist promptly.",
  "pt": "Educação em linguagem simples apenas — não é aconselhamento médico nem diagnóstico. Dor, inchaço, febre, trauma ou sangramento que não para: procure um dentista prontamente.",
  "es": "Solo educación en lenguaje simple — no es consejo médico ni un diagnóstico. Dolor, hinchazón, fiebre, trauma o sangrado que no se detiene: acude pronto a un dentista."
 }
}
TOPICS = DATA["topics"]
def guide(topic="bleeding_gums", lang="en", audience="adult", concerns=None):
    if lang not in ("en","pt","es"): lang="en"
    if topic not in TOPICS: raise ValueError(f"unknown topic: {topic} (choose from {sorted(TOPICS)})")
    t=TOPICS[topic][lang]; urgency=TOPICS[topic]["urgency"]
    concerns=concerns or []
    red=[c for c in concerns if any(w in str(c).lower() for w in ("swelling","inchaço","hinchazón","fever","febre","fiebre","trauma"))]
    if red: urgency=3
    return {"topic":topic,"lang":lang,"audience":audience,"title":t["title"],"plain":t["plain"],
      "steps":t["steps"],"urgency":urgency,"red_flags":red,
      "questions":DATA["questions"][lang],"disclaimer":DATA["disclaimer"][lang],
      "summary":{"stat1":len(TOPICS),"stat2":len(t["steps"]),"stat3":urgency,"stat4":len(DATA["questions"][lang])}}
def demo(): return guide("bleeding_gums","en","adult",["bleeding when flossing"])
def grafico():
    items=sorted(TOPICS.items()); W,H=760,360; bw=52; bars=""
    for i,(k,v) in enumerate(items):
        h=v["urgency"]*70; x=45+i*70; y=300-h
        color="#ffb454" if v["urgency"]>=3 else "#2dd4bf" if v["urgency"]==2 else "#7dd3fc"
        bars+=f'<rect x="{x}" y="{y}" width="{bw}" height="{h}" rx="9" fill="{color}"/>'
        bars+=f'<text x="{x+bw//2}" y="{y-8}" text-anchor="middle" font-size="14" fill="#eef6f5">{v["urgency"]}</text>'
        bars+=f'<text x="{x+bw//2}" y="322" text-anchor="middle" font-size="10" fill="#9fb8b2">{k[:9]}</text>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
      f'<rect width="{W}" height="{H}" rx="18" fill="#082226"/>'
      f'<text x="32" y="40" font-family="sans-serif" font-size="21" font-weight="bold" fill="#eef6f5">ARA 1146 · Topic urgency (1-3), plain-language guide</text>'
      f'<line x1="36" y1="300" x2="724" y2="300" stroke="#2b4f4c"/>{bars}</svg>\n')
