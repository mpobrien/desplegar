# Batch 01: first 50 P words of "Nov 12". Format per word:
# n: (construction, contrast, [(situation EN, frame ES with ____, answer, English), x4])
B = {
0: ("abonar algo (una cantidad, una factura) · abonar la tierra", "≈ **pagar**: *abonar* es más formal/administrativo; también = fertilizar", [
 ("A hotel receptionist says you pay at checkout.", "Puede ____ el importe al dejar la habitación.", "abonar", "You can **pay** the amount when you check out."),
 ("A gardener explains the spring routine.", "En primavera hay que ____ el césped.", "abonar", "In spring you have to **fertilize** the lawn."),
 ("Formal notice about a fine.", "La multa deberá ____ en un plazo de 20 días.", "abonarse", "The fine must **be paid** within 20 days."),
 ("Your bank shows the salary has come in.", "La empresa ya te ha ____ la nómina en la cuenta.", "abonado", "The company has already **paid** your salary into your account.")]),
1: ("abundar (en algo) · en X abundan los Y · abundar en (lo dicho)", "≈ **sobrar**: *sobrar* = haber más de lo necesario", [
 ("Describing a forest in autumn: mushrooms everywhere.", "En otoño, en este bosque ____ las setas.", "abundan", "In autumn, mushrooms **abound** in this forest."),
 ("A critic says the novel is full of clichés.", "La novela ____ en tópicos.", "abunda", "The novel **is full of** clichés."),
 ("Good job offers are scarce.", "Las buenas ofertas de trabajo no ____ precisamente.", "abundan", "Good job offers aren't exactly **plentiful**."),
 ("In a meeting, you build on a colleague's point (formal).", "____ en lo que ha dicho mi compañera…", "Abundando", "**Expanding on** what my colleague said…")]),
2: ("acaparar algo (la atención, el mercado, productos)", "≈ **almacenar**: guardar, sin quitárselo a otros", [
 ("Panic buying before lockdown.", "La gente ____ papel higiénico antes del confinamiento.", "acaparó", "People **hoarded** toilet paper before the lockdown."),
 ("The bride's dog stole the show.", "El perro de la novia ____ todas las miradas.", "acaparó", "The bride's dog **stole** all the attention."),
 ("Two companies dominate the market.", "Dos empresas ____ el 80 % del mercado.", "acaparan", "Two companies **control** 80% of the market."),
 ("A colleague who hogs every meeting.", "Siempre ____ la conversación en las reuniones.", "acapara", "He always **hogs** the conversation in meetings.")]),
4: ("accionar un mecanismo / una palanca / un botón", "≈ **activar**: más general; *accionar* = poner en marcha un mecanismo físico", [
 ("Safety instructions on a hatch.", "Para abrir la compuerta, ____ la palanca roja.", "accione", "To open the hatch, **pull** the red lever."),
 ("Someone set off the alarm by mistake.", "Alguien ____ la alarma sin querer.", "accionó", "Someone **set off** the alarm by accident."),
 ("Explaining how an automatic door works.", "Un pequeño motor ____ el mecanismo de la puerta.", "acciona", "A small motor **drives** the door mechanism."),
 ("A train driver in an emergency.", "El maquinista ____ el freno de emergencia.", "accionó", "The driver **applied** the emergency brake.")]),
5: ("acentuar algo · acentuarse (la crisis, las diferencias)", "≈ **subrayar**: destacar con palabras", [
 ("A makeup tip about eyeliner.", "Este delineador ____ la mirada.", "acentúa", "This eyeliner **accentuates** your eyes."),
 ("Economic report: things got worse this quarter.", "La crisis se ha ____ en el último trimestre.", "acentuado", "The crisis has **deepened** in the last quarter."),
 ("The pandemic widened inequality.", "La pandemia ____ las desigualdades que ya existían.", "acentuó", "The pandemic **heightened** existing inequalities."),
 ("A spelling rule: no accent mark needed on 'solo'.", "Según la RAE, ya no hace falta ____ «solo».", "acentuar", "According to the RAE, you no longer need to **put an accent on** 'solo'.")]),
6: ("una decisión / elección acertada · estar acertado (con algo)", "≈ **correcto**: *acertado* añade «bien pensado, oportuno»", [
 ("Praising a friend's career move.", "Cambiar de trabajo fue una decisión muy ____.", "acertada", "Changing jobs was a very **wise** decision."),
 ("The coach's substitutions worked.", "El entrenador estuvo muy ____ con los cambios.", "acertado", "The coach **got it right** with the substitutions."),
 ("You don't love a film's title.", "El título de la película no me parece muy ____.", "acertado", "I don't think the film's title is very **well chosen**."),
 ("Telling a colleague their remark hit the mark.", "Me pareció muy ____ tu comentario sobre el presupuesto.", "acertado", "I thought your comment on the budget was **spot on**.")]),
7: ("acicalarse (para algo)", "≈ **arreglarse**: más neutro; *acicalarse* = con mucho esmero", [
 ("Your brother took an hour getting ready for a date.", "Mi hermano se pasó una hora ____ para la cita.", "acicalándose", "My brother spent an hour **sprucing himself up** for the date."),
 ("A cat grooming itself in the sun.", "El gato se ____ al sol.", "acicalaba", "The cat **was grooming itself** in the sun."),
 ("Everyone got dressed up for the wedding photo.", "Todos se ____ para la foto de la boda.", "acicalaron", "Everyone **got dolled up** for the wedding photo."),
 ("Teasing a friend who looks very done up.", "¿Y tan ____? ¿Adónde vas?", "acicalado", "All **dolled up**? Where are you going?")]),
8: ("un lugar / ambiente acogedor · gente acogedora", "≈ **cómodo**: *cómodo* es físico; *acogedor* transmite calidez", [
 ("An Airbnb review of a small flat.", "El piso es pequeño pero muy ____.", "acogedor", "The flat is small but very **cozy**."),
 ("The locals treated you warmly.", "La gente del pueblo fue muy ____ con nosotros.", "acogedora", "The village people were very **welcoming** to us."),
 ("Recommending a café for reading.", "Es un café con un ambiente ____, ideal para leer.", "acogedor", "It's a café with a **cozy** atmosphere, perfect for reading."),
 ("Candles change the feel of the living room.", "Con unas velas, el salón queda mucho más ____.", "acogedor", "With a few candles, the living room feels much **cozier**.")]),
9: ("acoger a alguien · acoger algo (bien/mal) · acoger un evento", "≈ **recibir**: *acoger* implica dar refugio o aceptar", [
 ("A family took in a refugee child.", "Una familia de Valencia ____ a un niño refugiado.", "acogió", "A family in Valencia **took in** a refugee child."),
 ("Announcing where next year's summit will be.", "Barcelona ____ la cumbre el año que viene.", "acogerá", "Barcelona will **host** the summit next year."),
 ("The partners weren't enthusiastic about the proposal.", "Los socios ____ la propuesta con frialdad.", "acogieron", "The partners **received** the proposal coolly."),
 ("Thanking your hosts as you leave.", "Gracias por ____ tan bien.", "acogernos", "Thank you for **welcoming** us so warmly.")]),
10: ("acomodarse (en un sitio) · acomodarse a algo (adaptarse)", "≈ **adaptarse**: *acomodarse* sugiere comodidad, a veces conformismo", [
 ("An usher before the show starts.", "Por favor, ____ en sus asientos; la función va a empezar.", "acomódense", "Please **take** your seats; the show is about to start."),
 ("He's stopped trying at work.", "Se ha ____ en su puesto y ya no se esfuerza.", "acomodado", "He's **gotten too comfortable** in his job and doesn't try anymore."),
 ("The kids adapted fast to the new school.", "Los niños se ____ enseguida al nuevo colegio.", "acomodaron", "The kids **settled into** the new school right away."),
 ("Grandpa sinks into his armchair.", "El abuelo se ____ en el sillón y encendió la tele.", "acomodó", "Grandpa **settled** into his armchair and turned on the TV.")]),
13: ("acotar un tema / la búsqueda · acotar un terreno", "≈ **limitar**: *acotar* = marcar los límites precisos", [
 ("Your thesis advisor says the topic is too broad.", "Tu tema es demasiado amplio; tienes que ____.", "acotarlo", "Your topic is too broad; you need to **narrow it down**."),
 ("Police after an accident.", "La policía ____ la zona del accidente.", "acotó", "The police **cordoned off** the accident area."),
 ("Explaining search filters.", "Usa los filtros para ____ la búsqueda.", "acotar", "Use the filters to **narrow down** the search."),
 ("Kick-off meeting for a project.", "Primero hay que ____ el alcance del proyecto.", "acotar", "First we need to **define** the scope of the project.")]),
15: ("acrecentar algo (la fama, el patrimonio, las dudas)", "≈ **aumentar**: *acrecentar* es más culto, suele ir con cosas abstractas", [
 ("His silence made people more suspicious.", "Su silencio no hizo más que ____ las sospechas.", "acrecentar", "His silence only **heightened** suspicions."),
 ("She grew the family fortune.", "Supo ____ la fortuna familiar.", "acrecentar", "She knew how to **increase** the family fortune."),
 ("The award made him even more famous abroad.", "El premio ____ su fama internacional.", "acrecentó", "The prize **enhanced** his international fame."),
 ("Distance made her miss home more.", "La distancia ____ su nostalgia.", "acrecentaba", "Distance **deepened** her longing.")]),
16: ("adecuar algo a algo (normas, necesidades)", "≈ **adaptar**: *adecuar* es más técnico/administrativo", [
 ("A new law forces companies to change their policies.", "La empresa tendrá que ____ su política a la nueva ley.", "adecuar", "The company will have to **bring** its policy **into line with** the new law."),
 ("A building now has ramps and lifts.", "Han ____ el edificio para personas con movilidad reducida.", "adecuado", "They've **adapted** the building for people with reduced mobility."),
 ("A teacher adjusts to the group.", "La profesora ____ el ritmo de la clase al nivel del grupo.", "adecua", "The teacher **adjusts** the pace of the class to the group's level."),
 ("Advice to a disappointed friend.", "Tienes que ____ tus expectativas a la realidad.", "adecuar", "You need to **adjust** your expectations to reality.")]),
17: ("adentrarse en (un bosque, un tema)", "≈ **entrar**: *adentrarse* = ir hacia lo profundo", [
 ("Hikers went deep into the woods.", "Los excursionistas se ____ en el bosque.", "adentraron", "The hikers **went deep into** the forest."),
 ("Describing a psychological thriller.", "La novela se ____ en la mente de un asesino.", "adentra", "The novel **delves into** the mind of a killer."),
 ("Warning a swimmer about currents.", "No te ____ demasiado en el mar; hay corrientes.", "adentres", "Don't **go** too far **out** into the sea; there are currents."),
 ("The deeper you went into the subject, the harder it got.", "A medida que nos ____ en el tema, se complicaba.", "adentrábamos", "The further we **got into** the subject, the more complicated it became.")]),
18: ("una familia / persona adinerada", "≈ **rico**: *adinerado* es más formal y solo de dinero", [
 ("Her background.", "Creció en una familia ____ de Madrid.", "adinerada", "She grew up in a **wealthy** Madrid family."),
 ("Describing who lives in a neighborhood.", "El barrio está lleno de jubilados ____.", "adinerados", "The neighborhood is full of **well-off** retirees."),
 ("A charity's fundraising strategy.", "La fundación busca donantes ____.", "adinerados", "The foundation is looking for **wealthy** donors."),
 ("Gossip about his marriage.", "Se casó con una viuda ____.", "adinerada", "He married a **wealthy** widow.")]),
20: ("adjudicarse algo (un premio, un contrato, el mérito)", "≈ **ganar**: *adjudicarse* = obtenerlo en un concurso o competición; también atribuirse", [
 ("Sports headline after the final.", "España se ____ el título tras vencer a Italia.", "adjudicó", "Spain **claimed** the title after beating Italy."),
 ("A public tender result.", "Una constructora gallega se ____ la obra.", "adjudicó", "A Galician construction firm **won** the contract."),
 ("A colleague who steals credit.", "Siempre se ____ el mérito del trabajo de los demás.", "adjudica", "He always **takes** credit for other people's work."),
 ("A literary prize result.", "La autora se ____ el primer premio con su novela.", "adjudicó", "The author **won** first prize with her novel.")]),
21: ("hacer algo adrede", "≈ **a propósito**: sinónimo; *adrede* es algo más coloquial", [
 ("A child insists the vase was an accident.", "¡No lo he roto ____!", "adrede", "I didn't break it **on purpose**!"),
 ("You suspect she was late deliberately.", "Creo que llegó tarde ____ para no tener que saludarlo.", "adrede", "I think she arrived late **on purpose** so she wouldn't have to greet him."),
 ("Explaining an unpainted wall in a design.", "Dejaron la pared sin pintar ____; es parte del diseño.", "adrede", "They left the wall unpainted **deliberately**; it's part of the design."),
 ("Apologizing for a hurtful remark.", "Perdona, no lo dije ____.", "adrede", "Sorry, I didn't say it **on purpose**.")]),
22: ("adular a alguien", "≈ **halagar**: *halagar* puede ser sincero; *adular* es exagerado e interesado", [
 ("Courtiers seeking favors.", "Los cortesanos ____ al rey para conseguir favores.", "adulaban", "The courtiers **flattered** the king to win favors."),
 ("A colleague sucks up to the boss.", "No soporto cómo ____ al jefe en cada reunión.", "adula", "I can't stand how he **sucks up to** the boss at every meeting."),
 ("Advice about people who flatter you.", "Desconfía de quien te ____ demasiado.", "adula", "Don't trust anyone who **flatters** you too much."),
 ("He hates being fawned over.", "No le gusta que lo ____.", "adulen", "He doesn't like being **fawned over**.")]),
23: ("afianzar algo (una relación, el liderato, lo aprendido) · afianzarse", "≈ **reforzar**: *afianzar* = dar estabilidad duradera", [
 ("The win strengthens their lead in the league.", "Con esta victoria, el equipo ____ su liderato.", "afianza", "With this win, the team **consolidates** its lead."),
 ("Explaining the point of review exercises.", "Estos ejercicios sirven para ____ lo aprendido.", "afianzar", "These exercises help **consolidate** what you've learned."),
 ("A trip brought two friends closer.", "Su amistad se ____ durante el viaje.", "afianzó", "Their friendship **grew stronger** during the trip."),
 ("DIY advice about a shelf.", "____ bien la estantería a la pared antes de llenarla.", "Afianza", "**Secure** the shelf firmly to the wall before filling it.")]),
25: ("afincarse en (un lugar) · afincado en", "≈ **instalarse**: *afincarse* = establecerse para quedarse", [
 ("Profile of a British writer in Mallorca.", "Es un escritor británico ____ en Mallorca desde los noventa.", "afincado", "He's a British writer **based** in Mallorca since the nineties."),
 ("After years of travel, they settled down.", "Después de años viajando, se ____ en un pueblo de Asturias.", "afincaron", "After years of traveling, they **settled** in a village in Asturias."),
 ("A demographic trend on the coast.", "Cada vez más jubilados se ____ en la costa.", "afincan", "More and more retirees are **settling** on the coast."),
 ("News about an Argentine chef in Madrid.", "La chef argentina, ____ en Madrid, abre su tercer restaurante.", "afincada", "The Argentine chef, **based** in Madrid, is opening her third restaurant.")]),
26: ("afín a algo / alguien · campos / ideas afines", "≈ **parecido**: *afín* = con afinidad (de ideas, intereses, área)", [
 ("Describing a newspaper's political leaning.", "Es un periódico ____ al Gobierno.", "afín", "It's a newspaper **sympathetic** to the government."),
 ("Job ad requirements.", "Se requiere licenciatura en Economía o carreras ____.", "afines", "Degree in Economics or **related** fields required."),
 ("You met like-minded people at a conference.", "En el congreso conocí a gente muy ____ a mí.", "afín", "At the conference I met people very **like-minded** to me."),
 ("Comparing two languages.", "El español y el portugués son lenguas ____.", "afines", "Spanish and Portuguese are **related** languages.")]),
27: ("agilizar un trámite / un proceso", "≈ **acelerar**: *agilizar* = hacer más ágil quitando obstáculos", [
 ("A new tax-office system.", "El nuevo sistema ____ los trámites de la renta.", "agilizará", "The new system will **streamline** tax paperwork."),
 ("Politely asking an official to hurry.", "¿Podría ____ el proceso? Es urgente.", "agilizar", "Could you **speed up** the process? It's urgent."),
 ("Hospital waiting lists.", "Han contratado más médicos para ____ las listas de espera.", "agilizar", "They've hired more doctors to **speed up** waiting lists."),
 ("Online appointments made things faster.", "La cita online ha ____ mucho la atención.", "agilizado", "Online appointments have really **sped up** service.")]),
28: ("agotar algo (recursos, la paciencia) · agotar a alguien", "≠ **agotarse**: quedarse sin existencias / sin fuerzas", [
 ("End of a long day with the kids.", "Los niños me han ____ hoy.", "agotado", "The kids have **worn** me **out** today."),
 ("Your patience has run out with someone.", "Has ____ mi paciencia.", "agotado", "You've **exhausted** my patience."),
 ("Negotiations have failed every way.", "Hemos ____ todas las vías de negociación.", "agotado", "We've **exhausted** every avenue of negotiation."),
 ("Environmental impact of overfishing.", "La pesca intensiva ____ los recursos marinos.", "agota", "Intensive fishing **depletes** marine resources.")]),
29: ("agotarse (las entradas, las existencias, el tiempo)", "≠ **agotar**: transitivo, consumir algo", [
 ("Concert tickets went fast.", "Las entradas se ____ en diez minutos.", "agotaron", "The tickets **sold out** in ten minutes."),
 ("A shop assistant about your size.", "Lo siento, esa talla está ____.", "agotada", "Sorry, that size is **sold out**."),
 ("A deadline is close.", "Se nos ____ el tiempo.", "agota", "We're **running out** of time."),
 ("Your phone is about to die.", "Se me está ____ la batería del móvil.", "agotando", "My phone battery is **running out**.")]),
30: ("agravar algo (la situación, una enfermedad) · agravarse", "≈ **empeorar**: *agravar* es más formal, implica más gravedad", [
 ("The drought made the fires worse.", "La sequía ____ los incendios.", "agravó", "The drought **made** the fires **worse**."),
 ("A hospital update.", "El estado del paciente se ____ durante la noche.", "agravó", "The patient's condition **worsened** overnight."),
 ("Warning someone against lying.", "Mentir solo ____ la situación.", "agravará", "Lying will only **make** the situation **worse**."),
 ("A legal point about drunk driving.", "Ir borracho ____ el delito.", "agrava", "Being drunk **aggravates** the offense.")]),
31: ("aguantar algo / a alguien · no aguantar más · aguantar la respiración / la risa", "≈ **soportar**: más formal; *aguantar* también = sostener", [
 ("You've had it with your noisy neighbor.", "No ____ más a mi vecino.", "aguanto", "I can't **stand** my neighbor anymore."),
 ("A challenge at the pool.", "¿Cuánto tiempo puedes ____ la respiración?", "aguantar", "How long can you **hold** your breath?"),
 ("You need a hand while you find a tool.", "____ esto un momento mientras busco el destornillador.", "Aguanta", "**Hold** this for a second while I find the screwdriver."),
 ("Something was too funny at a serious moment.", "No pude ____ la risa.", "aguantar", "I couldn't **hold back** my laughter.")]),
32: ("aguardar a alguien / algo · aguardar + inf.", "≈ **esperar**: *aguardar* es más formal o literario", [
 ("A sign in a waiting room.", "Por favor, ____ su turno.", "aguarden", "Please **wait** your turn."),
 ("Something unexpected was waiting at home.", "En casa les ____ una sorpresa.", "aguardaba", "A surprise **awaited** them at home."),
 ("Press outside the courthouse.", "Decenas de periodistas ____ a la salida del juzgado.", "aguardaban", "Dozens of journalists **were waiting** outside the courthouse."),
 ("Anxiously waiting for medical results.", "Estamos ____ los resultados de la biopsia.", "aguardando", "We're **awaiting** the biopsy results.")]),
34: ("aislar a alguien / algo (de) · aislar del frío / del ruido", "Dos sentidos: *isolate* / *insulate*", [
 ("Hospital infection control.", "Hay que ____ al paciente para evitar contagios.", "aislar", "The patient has to be **isolated** to prevent infection."),
 ("Winterizing your flat.", "Vamos a ____ las ventanas para no pasar frío.", "aislar", "We're going to **insulate** the windows so we don't get cold."),
 ("Since the divorce he avoids everyone.", "Desde el divorcio se ha ____ de todos.", "aislado", "Since the divorce he's **cut himself off** from everyone."),
 ("A lab breakthrough.", "Los investigadores lograron ____ el virus.", "aislar", "The researchers managed to **isolate** the virus.")]),
35: ("ajeno a algo (no enterado / no implicado) · lo ajeno", "≈ **extraño**: *ajeno* = de otro, o que no participa", [
 ("Telling a child not to touch other people's things.", "No toques las cosas ____.", "ajenas", "Don't touch **other people's** things."),
 ("She had no idea she was in danger.", "Ella seguía leyendo en el parque, ____ al peligro.", "ajena", "She kept reading in the park, **unaware of** the danger."),
 ("An airline's apology for a delay.", "El retraso se debe a causas ____ a nuestra voluntad.", "ajenas", "The delay is due to circumstances **beyond** our control."),
 ("A proverb-like piece of advice.", "Hay que aprender de los errores ____.", "ajenos", "You should learn from **other people's** mistakes.")]),
36: ("alardear de algo", "≈ **presumir**: casi sinónimo; *alardear* es más ostentoso", [
 ("A friend who won't stop talking about his car.", "Siempre ____ de su coche nuevo.", "alardea", "He's always **bragging** about his new car."),
 ("She succeeded quietly.", "Lo consiguió sin ____ de ello.", "alardear", "She pulled it off without **showing off** about it."),
 ("Political criticism of jobs data.", "El Gobierno ____ de las cifras de empleo.", "alardea", "The government **boasts** about the employment figures."),
 ("She won but stayed modest.", "Ganó, pero no ____ de nada.", "alardeó", "She won, but she didn't **brag** about anything.")]),
37: ("alargar algo (una reunión, una estancia, una prenda) · alargarse", "≈ **prolongar**: más formal; *alargar* también = longitud física", [
 ("The meeting went way over time.", "La reunión se ____ hasta las nueve.", "alargó", "The meeting **dragged on** until nine."),
 ("At the tailor's.", "¿Me puede ____ los pantalones dos centímetros?", "alargar", "Could you **lengthen** my trousers by two centimeters?"),
 ("A painful goodbye.", "No ____ más la despedida.", "alargues", "Don't **drag out** the goodbye any longer."),
 ("Extending your holiday.", "Hemos decidido ____ las vacaciones una semana.", "alargar", "We've decided to **extend** our vacation by a week.")]),
38: ("albergar a gente / obras · albergar esperanzas / dudas", "≈ **acoger**: *albergar* = alojar o contener (también sentimientos)", [
 ("Describing a museum's collection.", "El museo ____ más de 3.000 obras.", "alberga", "The museum **houses** over 3,000 works."),
 ("A missing-person search.", "La familia todavía ____ la esperanza de encontrarlo con vida.", "alberga", "The family still **holds out** hope of finding him alive."),
 ("A sports center during a flood.", "El polideportivo ____ a cien evacuados.", "albergó", "The sports center **sheltered** a hundred evacuees."),
 ("Defending someone's innocence.", "No ____ ninguna duda sobre su inocencia.", "albergo", "I **harbor** no doubts about his innocence.")]),
39: ("alegar que… · alegar algo (motivos, ignorancia)", "≈ **argumentar**: *alegar* = presentar como excusa o razón, a menudo legal", [
 ("He skipped work with an excuse.", "Faltó al trabajo ____ que estaba enfermo.", "alegando", "He skipped work **claiming** he was sick."),
 ("A trial defense.", "La defensa ____ legítima defensa.", "alegó", "The defense **pleaded** self-defense."),
 ("Not knowing the rule is no excuse.", "No puedes ____ que no conocías la norma.", "alegar", "You can't **claim** you didn't know the rule."),
 ("An official letter about objections.", "Tiene diez días para ____ lo que considere oportuno.", "alegar", "You have ten days to **submit** any objections you consider appropriate.")]),
40: ("alentar a alguien a + inf. · alentar algo", "≈ **animar**: *alentar* es más formal; ≠ *fomentar* (hábito)", [
 ("Her parents pushed her to keep studying.", "Sus padres siempre la ____ a seguir estudiando.", "alentaron", "Her parents always **encouraged** her to keep studying."),
 ("Fans in the stands.", "Miles de aficionados ____ al equipo desde las gradas.", "alentaban", "Thousands of fans **cheered on** the team from the stands."),
 ("Criticizing housing policy.", "Estas medidas ____ la especulación.", "alientan", "These measures **encourage** speculation."),
 ("Early data looks good.", "Los primeros datos ____ cierto optimismo.", "alientan", "The early data **gives grounds for** some optimism.")]),
41: ("estar alicaído", "≈ **desanimado**: *alicaído* es más visual (cabizbajo, sin energía)", [
 ("A friend since the breakup.", "Desde que lo dejó con su novia está muy ____.", "alicaído", "Since he broke up with his girlfriend he's been really **down**."),
 ("Players after a defeat.", "Los jugadores se fueron ____ al vestuario.", "alicaídos", "The players went off to the dressing room **dejected**."),
 ("A wilting houseplant.", "La planta está un poco ____; necesita agua.", "alicaída", "The plant is a bit **droopy**; it needs water."),
 ("Retail after the holidays.", "El consumo sigue ____ tras las fiestas.", "alicaído", "Consumer spending remains **sluggish** after the holidays.")]),
42: ("aliviar el dolor / la tensión / la carga", "≈ **calmar**: *aliviar* = quitar parte de un peso o sufrimiento", [
 ("A pharmacist's advice.", "El ibuprofeno te ____ el dolor.", "aliviará", "Ibuprofen will **relieve** the pain."),
 ("A joke in a tense meeting.", "Su broma ____ la tensión de la reunión.", "alivió", "His joke **eased** the tension in the meeting."),
 ("Arguing for a new hire.", "Contratar a alguien nos ____ la carga de trabajo.", "aliviaría", "Hiring someone would **lighten** our workload."),
 ("Hearing someone is safe.", "Me ____ mucho saber que estabas bien.", "alivió", "It was a huge **relief** to know you were OK.")]),
43: ("almacenar algo (datos, mercancía, energía)", "≈ **acaparar**: acumular para quitárselo a otros", [
 ("A phone's storage.", "Este móvil puede ____ miles de fotos.", "almacenar", "This phone can **store** thousands of photos."),
 ("Label on a medicine box.", "____ en un lugar fresco y seco.", "Almacénese", "**Store** in a cool, dry place."),
 ("Explaining a warehouse.", "En esta nave ____ la mercancía antes de distribuirla.", "almacenamos", "In this warehouse we **store** goods before distributing them."),
 ("Biology class.", "El cuerpo ____ grasa como reserva de energía.", "almacena", "The body **stores** fat as an energy reserve.")]),
45: ("amargar(le) algo a alguien (el día, la vida) · amargarse", "≈ **estropear**: *amargar* añade malestar emocional", [
 ("Bad news first thing in the morning.", "Esa noticia me ha ____ el día.", "amargado", "That news has **ruined** my day."),
 ("Telling a friend not to dwell on it.", "No te ____ por eso; no vale la pena.", "amargues", "Don't **get bitter** about it; it's not worth it."),
 ("A neighbor everyone hates.", "El vecino del quinto nos ____ la vida a todos.", "amarga", "The guy on the fifth floor **makes** everyone's life **miserable**."),
 ("Coffee left too long.", "Si lo dejas mucho tiempo, el café se ____.", "amarga", "If you leave it too long, the coffee **turns bitter**.")]),
46: ("vendedor ambulante · venta ambulante · circo ambulante", "≈ **itinerante**: más formal (exposición itinerante)", [
 ("Describing a beach in summer.", "En la playa hay muchos vendedores ____.", "ambulantes", "There are lots of **street** vendors on the beach."),
 ("A new city ordinance.", "El ayuntamiento ha prohibido la venta ____ en el centro.", "ambulante", "The council has banned **street** vending in the center."),
 ("Something arrived in the village.", "Llegó al pueblo un circo ____.", "ambulante", "A **traveling** circus came to the village."),
 ("A rural service.", "Una biblioteca ____ recorre los pueblos de la sierra.", "ambulante", "A **mobile** library tours the mountain villages.")]),
47: ("amenizar una fiesta / un viaje / la velada", "≈ **animar**: *amenizar* = hacer agradable o entretenido", [
 ("Planning a dinner event.", "Un grupo de jazz ____ la cena.", "amenizará", "A jazz band will **liven up** the dinner."),
 ("A long car journey.", "Contó chistes para ____ el viaje.", "amenizar", "He told jokes to **make** the trip **more fun**."),
 ("Wedding planning question.", "¿Quién va a ____ la boda?", "amenizar", "Who's going to **provide the entertainment** at the wedding?"),
 ("Tips for giving a talk.", "Usa ejemplos divertidos para ____ la charla.", "amenizar", "Use funny examples to **liven up** the talk.")]),
48: ("aminorar la marcha / la velocidad / el impacto", "≈ **reducir**: *aminorar*, sobre todo velocidad o intensidad", [
 ("A driving instructor near a school.", "____ la marcha; hay un colegio.", "Aminora", "**Slow down**; there's a school."),
 ("Government aid package.", "Las ayudas buscan ____ el impacto de la crisis.", "aminorar", "The aid aims to **lessen** the impact of the crisis."),
 ("A train approaching the station.", "El tren ____ la velocidad al acercarse a la estación.", "aminoró", "The train **reduced** speed as it approached the station."),
 ("Weather update.", "El viento ____ durante la noche.", "aminoró", "The wind **died down** during the night.")]),
49: ("amortiguar un golpe / el ruido / el impacto", "≈ **aminorar**: *amortiguar* = absorber la fuerza", [
 ("A skier's lucky fall.", "La nieve ____ la caída.", "amortiguó", "The snow **cushioned** the fall."),
 ("Why you bought a rug.", "La alfombra ____ el ruido de los pasos.", "amortigua", "The rug **muffles** the sound of footsteps."),
 ("Selling running shoes.", "Estas zapatillas ____ el impacto al correr.", "amortiguan", "These shoes **absorb** the impact when you run."),
 ("Savings during unemployment.", "Los ahorros ____ el golpe del paro.", "amortiguaron", "Their savings **softened** the blow of unemployment.")]),
50: ("antaño (adv.) · de antaño", "≈ **antiguamente**: *antaño* es más literario o nostálgico", [
 ("A village that has emptied out.", "El pueblo, ____ próspero, está hoy casi vacío.", "antaño", "The village, **once** prosperous, is almost empty today."),
 ("Nostalgia about festivals.", "Ya no se celebran las fiestas como ____.", "antaño", "Festivals aren't celebrated like **in the old days** anymore."),
 ("A fallen football club.", "El club ya no es el gigante de ____.", "antaño", "The club is no longer the giant of **old**."),
 ("Technology progress.", "Lo que ____ parecía imposible hoy es rutina.", "antaño", "What **once** seemed impossible is routine today.")]),
52: ("apestar (a algo)", "≈ **oler mal**: *apestar* es más fuerte y coloquial; figurado = ser sospechoso", [
 ("Opening the fridge.", "La nevera ____ a pescado.", "apesta", "The fridge **stinks** of fish."),
 ("A shady deal.", "Este negocio ____ a corrupción.", "apesta", "This deal **reeks** of corruption."),
 ("Gym clothes.", "Después del gimnasio, mi ropa ____.", "apesta", "After the gym, my clothes **stink**."),
 ("A garbage strike.", "Durante la huelga de basuras, toda la calle ____.", "apestaba", "During the garbage strike, the whole street **stank**.")]),
53: ("apetecerle algo a alguien (me apetece + inf. / sustantivo)", "≈ **querer**: *apetecer* = ganas del momento", [
 ("Offering a treat on a hot day.", "¿Te ____ un helado?", "apetece", "**Do you fancy** an ice cream?"),
 ("Declining an invitation.", "Hoy no me ____ nada salir.", "apetece", "I really **don't feel like** going out today."),
 ("Letting someone choose.", "Haz lo que te ____.", "apetezca", "Do whatever you **feel like**."),
 ("Explaining a spontaneous trip.", "Nos ____ ir a la playa, así que fuimos.", "apetecía", "We **felt like** going to the beach, so we went.")]),
54: ("aplacar la ira / el hambre / los ánimos", "≈ **calmar**: *aplacar* = calmar algo intenso o violento", [
 ("A club statement after angry protests.", "El club intentó ____ a los aficionados con un comunicado.", "aplacar", "The club tried to **placate** the fans with a statement."),
 ("A quick snack.", "Comí una manzana para ____ el hambre.", "aplacar", "I ate an apple to **stave off** my hunger."),
 ("He stayed furious.", "Nada conseguía ____ su furia.", "aplacar", "Nothing could **appease** his fury."),
 ("Markets stayed nervous.", "Las medidas no ____ la inquietud de los mercados.", "aplacaron", "The measures didn't **calm** market jitters.")]),
55: ("aplastar algo / a alguien", "≈ **derrotar**: *aplastar* = vencer de forma contundente; literal: comprimir", [
 ("Recycling instructions.", "____ las latas antes de tirarlas al contenedor.", "Aplasta", "**Crush** the cans before throwing them in the bin."),
 ("A lopsided match.", "El Madrid ____ al rival por 5-0.", "aplastó", "Madrid **crushed** their opponent 5–0."),
 ("History: a rebellion.", "El ejército ____ la rebelión en dos días.", "aplastó", "The army **crushed** the rebellion in two days."),
 ("A ruined hat.", "Alguien se sentó encima y me ____ el sombrero.", "aplastó", "Someone sat on it and **squashed** my hat.")]),
56: ("apostar (dinero) a algo · apostar por algo / alguien (respaldar)", "≈ **arriesgar**: *apostar por* = elegir y comprometerse con", [
 ("Confident he won't show up.", "Te ____ lo que quieras a que no viene.", "apuesto", "I'll **bet** you anything he doesn't come."),
 ("A company's strategy.", "La empresa ____ por las energías renovables.", "apuesta", "The company **is betting on** renewable energy."),
 ("At the racetrack.", "____ cien euros al caballo negro.", "Aposté", "I **bet** a hundred euros on the black horse."),
 ("The coach trusted the youth players.", "El entrenador ____ por los jugadores jóvenes.", "apostó", "The coach **backed** the young players.")]),
57: ("apresurarse a + inf.", "≈ **darse prisa**: *apresurarse* es más formal", [
 ("The ministry reacted quickly to a story.", "El ministerio se ____ a desmentir la noticia.", "apresuró", "The ministry **was quick to** deny the story."),
 ("Advice: don't judge too fast.", "No te ____ a sacar conclusiones.", "apresures", "Don't **rush** to conclusions."),
 ("An evacuation.", "Los pasajeros se ____ hacia las salidas.", "apresuraron", "The passengers **hurried** toward the exits."),
 ("He realized his mistake.", "Se ____ a pedir disculpas.", "apresuró", "He **hastened** to apologize.")]),
59: ("ser / estar arisco (con alguien)", "≈ **antipático**: *arisco* = que rehúye el trato o el contacto", [
 ("A stray cat.", "El gato callejero es muy ____; no se deja tocar.", "arisco", "The stray cat is very **skittish**; it won't let you touch it."),
 ("Your teenager lately.", "Mi hijo adolescente está muy ____ últimamente.", "arisco", "My teenage son has been very **surly** lately."),
 ("A short phone call.", "Me contestó de forma ____ y colgó.", "arisca", "She answered **curtly** and hung up."),
 ("Bad service.", "El camarero fue bastante ____ con nosotros.", "arisco", "The waiter was pretty **unfriendly** to us.")]),
}
