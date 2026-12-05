#!/usr/bin/env python3
"""Builds pilot.json: productive-card context pools + discrimination variants for the 20 business verbs.
Each production context: (situation cue in English, Spanish frame with ____, answer, English translation)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

P = {}  # lemma -> dict(card, construction, contrast, contexts)
def item(lemma, card, construction, contrast, contexts):
    P[lemma] = dict(card_id=card, construction=construction, contrast=contrast, contexts=contexts)

item("adjuntar", "UtIHfb8c", "adjuntar algo (a un correo, a una solicitud)",
     "≠ **acompañar**: ir o estar con alguien",
     [("Emailing HR: your CV is attached to this message.", "Le ____ mi currículum en este correo.", "adjunto", "I'm **attaching** my CV to this email."),
      ("A form's instructions: include a copy of your ID with the application.", "Es obligatorio ____ una fotocopia del DNI a la solicitud.", "adjuntar", "You must **attach** a photocopy of your ID to the application."),
      ("You forgot the file and are apologizing.", "Perdona, se me olvidó ____ el archivo; te lo reenvío.", "adjuntar", "Sorry, I forgot to **attach** the file; I'll resend it."),
      ("Pointing a colleague to the invoice you sent along yesterday.", "Revisa la factura que te ____ ayer.", "adjunté", "Check the invoice I **attached** yesterday.")])
item("acompañar", "5DRJCq3a", "acompañar a alguien (a un lugar) · acompañar algo con/de algo",
     "≠ **adjuntar**: añadir un archivo o documento",
     [("It's late; you offer to walk a friend home.", "Es tarde; si quieres, te ____ a casa.", "acompaño", "It's late; if you like, I'll **walk** you home."),
      ("A waiter asks what side dish you want with the steak.", "¿Con qué quiere ____ el filete? ¿Patatas o ensalada?", "acompañar", "What would you like **with** the steak? Fries or salad?"),
      ("Offering condolences (set phrase).", "Te ____ en el sentimiento.", "acompaño", "I'm so sorry for your loss. (lit. I **accompany** you in your grief)"),
      ("A guitarist played behind the singer all night.", "Un guitarrista la ____ durante todo el concierto.", "acompañó", "A guitarist **accompanied** her throughout the concert.")])
item("acordar", "QCkFHGUR", "acordar + infinitivo · acordar algo (ojo: acordarse de = recordar)",
     "≠ **consensuar**: acuerdo aceptado por todos tras negociar",
     [("Two friends quickly settle on a meeting point.", "____ vernos en la puerta del cine a las ocho.", "Acordamos", "We **agreed** to meet at the cinema entrance at eight."),
      ("Buyer and seller shake hands on a price in five minutes.", "Comprador y vendedor ____ un precio en cinco minutos.", "acordaron", "Buyer and seller **agreed on** a price in five minutes."),
      ("Reminding someone of a deal you two made.", "Habíamos ____ no hablar de trabajo los fines de semana.", "acordado", "We had **agreed** not to talk about work on weekends."),
      ("News: the two countries agreed to a ceasefire.", "Ambos países han ____ un alto el fuego de 48 horas.", "acordado", "Both countries have **agreed to** a 48-hour ceasefire.")])
item("consensuar", "XslTyfPN", "consensuar algo (con alguien / entre todos)",
     "≠ **acordar**: simplemente decidir algo juntos, sin subrayar el proceso",
     [("After long negotiations, every group signs off on one text.", "Tras meses de negociación, los grupos lograron ____ un texto común.", "consensuar", "After months of negotiation, the groups managed to **reach consensus on** a common text."),
      ("A manager: I won't impose the vacation schedule; the whole team will work it out.", "No voy a imponer las vacaciones: las vamos a ____ entre todos.", "consensuar", "I'm not going to impose the vacation schedule: we'll **work it out together**."),
      ("Critics complain the reform was pushed through without anyone's buy-in.", "Los críticos dicen que la reforma no se ____ con nadie.", "consensuó", "Critics say the reform wasn't **agreed with** anyone."),
      ("After much discussion, the family lands on a solution everyone accepts.", "Después de mucho hablar, la familia ____ una solución que convencía a todos.", "consensuó", "After much discussion, the family **reached** a solution everyone was happy with.")])
item("rescindir", "g3cdQGvW", "rescindir un contrato / un acuerdo",
     "≠ **revocar**: anular una decisión, orden o permiso",
     [("Your landlord can end the lease if you don't pay.", "Si no pagas, el casero puede ____ el contrato de alquiler.", "rescindir", "If you don't pay, the landlord can **terminate** the lease."),
      ("Football news: club and player part ways by mutual agreement.", "El club y el jugador ____ el contrato de mutuo acuerdo.", "rescindieron", "The club and the player **terminated** the contract by mutual agreement."),
      ("The company is pulling out of a supply deal early.", "La empresa ha decidido ____ el acuerdo de suministro antes de tiempo.", "rescindir", "The company has decided to **terminate** the supply agreement early."),
      ("A contract clause about ending it with notice.", "Cualquiera de las partes podrá ____ el contrato con un preaviso de 30 días.", "rescindir", "Either party may **terminate** the contract with 30 days' notice.")])
item("revocar", "dVBAtb83", "revocar una sentencia / un permiso / una orden / un poder",
     "≠ **rescindir**: romper un contrato",
     [("A higher court overturns a conviction.", "El Supremo ____ la condena por falta de pruebas.", "revocó", "The Supreme Court **overturned** the conviction for lack of evidence."),
      ("City hall pulls a bar's license after complaints.", "El ayuntamiento ____ la licencia del bar tras las quejas.", "revocó", "City hall **revoked** the bar's license after the complaints."),
      ("You want to cancel the power of attorney you gave your brother.", "Quiero ____ el poder notarial que le di a mi hermano.", "revocar", "I want to **revoke** the power of attorney I gave my brother."),
      ("A minister reverses an order he signed last week.", "El ministro ____ la orden que había firmado una semana antes.", "revocó", "The minister **rescinded** the order he had signed a week earlier.")])
item("reembolsar", "du0koaxd", "reembolsar algo (a alguien) — devolver lo pagado",
     "≠ **indemnizar**: pagar para compensar un daño",
     [("Shop policy: return the shoes within 30 days and get your money back.", "Si devuelve los zapatos en 30 días, le ____ el importe.", "reembolsamos", "If you return the shoes within 30 days, we'll **refund** the amount."),
      ("Work trip: the company will pay you back for the hotel.", "La empresa me ____ el hotel cuando presente las facturas.", "reembolsará", "The company will **reimburse** me for the hotel when I submit the receipts."),
      ("The concert was canceled and you still haven't got your ticket money back.", "Han cancelado el concierto y todavía no me han ____ la entrada.", "reembolsado", "They canceled the concert and still haven't **refunded** my ticket."),
      ("Insurance pays you back for medical costs you fronted.", "El seguro me ____ el 80 % de los gastos médicos que adelanté.", "reembolsó", "The insurance **reimbursed** me 80% of the medical costs I paid up front.")])
item("indemnizar", "2s7NIVRW", "indemnizar a alguien (por algo)",
     "≠ **reembolsar**: devolver exactamente lo pagado",
     [("A six-hour delay: the airline owes passengers compensation on top of the ticket.", "La aerolínea tendrá que ____ a los pasajeros por el retraso de seis horas.", "indemnizar", "The airline will have to **compensate** the passengers for the six-hour delay."),
      ("Unfair dismissal ruling.", "El juez declaró improcedente el despido y obligó a la empresa a ____ al trabajador.", "indemnizar", "The judge ruled the dismissal unfair and ordered the company to **compensate** the worker."),
      ("Your leak flooded the neighbor's flat; your insurer paid for the damage.", "Mi seguro ____ al vecino por los daños de la inundación.", "indemnizó", "My insurance **compensated** the neighbor for the flood damage."),
      ("After the drought, the government will pay farmers for lost crops.", "El Gobierno ____ a los agricultores por las cosechas perdidas.", "indemnizará", "The government will **compensate** farmers for the lost harvests.")])
item("fomentar", "F8V8cxDy", "fomentar + hábito/actitud/actividad (crecimiento gradual)",
     "≠ **promover**: poner en marcha activamente; ascender a alguien",
     [("Reading at home slowly builds a love of books.", "Leer en casa ____ el gusto por los libros.", "fomenta", "Reading at home **fosters** a love of books."),
      ("Critics say the app feeds addiction.", "Los críticos dicen que la aplicación ____ la adicción.", "fomenta", "Critics say the app **encourages** addiction."),
      ("A good teacher creates a climate of cooperation.", "Un buen profesor ____ la cooperación entre sus alumnos.", "fomenta", "A good teacher **fosters** cooperation among his students."),
      ("Inequality breeds resentment.", "La desigualdad ____ el resentimiento.", "fomenta", "Inequality **breeds** resentment.")])
item("promover", "s1zrhFeY", "promover una iniciativa/ley/campaña · promover a alguien a + cargo",
     "≠ **fomentar**: hacer crecer algo poco a poco",
     [("Some neighbors launched a petition.", "Un grupo de vecinos ha ____ una recogida de firmas.", "promovido", "A group of neighbors has **launched** a petition."),
      ("She got a promotion to CEO in March.", "La ____ a directora general en marzo.", "promovieron", "She was **promoted** to CEO in March."),
      ("Naming the party that pushed the law through.", "Fue el partido verde el que ____ la ley.", "promovió", "It was the Green Party that **sponsored** the law."),
      ("A foundation that sets up cultural projects in rural areas.", "La fundación ____ proyectos culturales en zonas rurales.", "promueve", "The foundation **promotes** cultural projects in rural areas.")])
item("eliminar", "Nh8wrsKL", "eliminar algo · quedar eliminado (por perder)",
     "≠ **descalificar**: expulsar por romper las reglas",
     [("Editing a document: get rid of the repeated paragraphs.", "____ los párrafos repetidos antes de enviarlo.", "Elimina", "**Delete** the repeated paragraphs before sending it."),
      ("Your team was knocked out in the first round.", "Mi equipo quedó ____ en la primera ronda.", "eliminado", "My team was **knocked out** in the first round."),
      ("A doctor tells you to cut sugar out completely.", "Le recomiendo ____ el azúcar de su dieta.", "eliminar", "I recommend you **cut** sugar **out** of your diet."),
      ("Reality show: the audience voted a contestant off.", "El público ____ a la concursante con el 60 % de los votos.", "eliminó", "The audience **voted off** the contestant with 60% of the vote.")])
item("descalificar", "uhhMhy0Q", "descalificar a alguien (por + infracción)",
     "≠ **eliminar**: quedar fuera por perder",
     [("A swimmer is thrown out for a false start.", "____ al nadador por salida nula.", "Descalificaron", "They **disqualified** the swimmer for a false start."),
      ("A firm is thrown out of a public tender for missing paperwork.", "La empresa fue ____ del concurso por no presentar la documentación.", "descalificada", "The company was **disqualified** from the tender for not submitting the paperwork."),
      ("A chess player is caught checking their phone.", "El árbitro ____ al jugador por consultar el móvil durante la partida.", "descalificó", "The referee **disqualified** the player for checking his phone during the game."),
      ("Contest rules about plagiarism.", "Si se detecta plagio, el trabajo quedará ____ automáticamente.", "descalificado", "If plagiarism is detected, the entry will be automatically **disqualified**.")])
item("emitir", "OUxipD6o", "emitir un programa/comunicado/señal/sonido/billetes/opinión",
     "≠ **expedir**: extender un documento oficial",
     [("Public TV will air the final live.", "La televisión pública ____ la final en directo.", "emitirá", "Public TV will **broadcast** the final live."),
      ("The company put out a statement denying everything.", "La empresa ____ un comunicado negando las acusaciones.", "emitió", "The company **issued** a statement denying the accusations."),
      ("The device beeps when the battery is low.", "El aparato ____ un pitido cuando queda poca batería.", "emite", "The device **gives off** a beep when the battery is low."),
      ("The central bank will put new banknotes into circulation.", "El Banco Central ____ billetes nuevos el año que viene.", "emitirá", "The Central Bank will **issue** new banknotes next year.")])
item("expedir", "ZcY9UsZk", "expedir un pasaporte/certificado/título/permiso",
     "≠ **emitir**: lanzar o difundir (señal, sonido, comunicado)",
     [("The civil registry produces birth certificates within 24 hours.", "El Registro Civil ____ certificados de nacimiento en 24 horas.", "expide", "The Civil Registry **issues** birth certificates within 24 hours."),
      ("Asking which authority gave someone this license.", "¿Qué organismo le ____ este permiso de conducir?", "expidió", "Which agency **issued** you this driver's license?"),
      ("The diploma came from the University of Salamanca.", "El título fue ____ por la Universidad de Salamanca.", "expedido", "The degree was **issued** by the University of Salamanca."),
      ("At this police station they hand you the passport on the spot.", "En esta comisaría te ____ el pasaporte en el momento.", "expiden", "At this police station they **issue** your passport on the spot.")])
item("requerir", "tjckp8S8", "requerir algo · se requiere · requerir a alguien que + subj. (legal)",
     "≠ **exigir**: pedir con firmeza, como un derecho",
     [("Job ad: advanced English is a requirement.", "Se ____ nivel avanzado de inglés.", "requiere", "Advanced English **required**."),
      ("This recipe takes a lot of prep time.", "Esta receta ____ mucho tiempo de preparación.", "requiere", "This recipe **requires** a lot of prep time."),
      ("A court formally summons a witness.", "El juzgado lo ____ para que compareciera el lunes.", "requirió", "The court **summoned** him to appear on Monday."),
      ("The situation needs urgent attention.", "La situación ____ atención inmediata.", "requiere", "The situation **requires** immediate attention.")])
item("exigir", "9isJIpSK", "exigir algo (a alguien) · exigir que + subj.",
     "≠ **requerir**: necesitar (sin presión)",
     [("Protesters demand the minister step down.", "Los manifestantes ____ la dimisión del ministro.", "exigen", "The protesters **demand** the minister's resignation."),
      ("An angry customer insists on talking to the manager.", "Un cliente ____ hablar con el encargado.", "exige", "A customer **is demanding** to speak to the manager."),
      ("Your perfectionist boss.", "Mi jefa nos ____ que todo esté perfecto.", "exige", "My boss **demands** that everything be perfect."),
      ("You insist on a written explanation, as is your right.", "____ una explicación por escrito; tengo derecho a ella.", "Exijo", "I **demand** a written explanation; I'm entitled to it.")])
item("proveer", "CpTLp6XH", "proveer a alguien de algo · proveerse de algo",
     "≠ **abastecer**: suministro regular de consumo (agua, comida, combustible)",
     [("The organization equipped the volunteers with gloves and masks.", "La organización ____ a los voluntarios de guantes y mascarillas.", "proveyó", "The organization **provided** the volunteers with gloves and masks."),
      ("The school gives each student a tablet.", "El colegio ____ a cada alumno de una tableta.", "provee", "The school **provides** each student with a tablet."),
      ("Before the hike, you got yourselves maps and a compass.", "Antes de la excursión nos ____ de mapas y una brújula.", "proveímos", "Before the hike we **equipped ourselves** with maps and a compass."),
      ("The ministry will equip hospitals with new machines.", "El ministerio ____ a los hospitales de nuevos equipos.", "proveerá", "The ministry will **provide** hospitals with new equipment.")])
item("abastecer", "qf009Lym", "abastecer a/X de agua/comida/combustible · abastecerse de",
     "≠ **proveer**: dar lo necesario, en general",
     [("A single power plant supplies the whole island.", "Una sola central ____ de electricidad a toda la isla.", "abastece", "A single power plant **supplies** the whole island with electricity."),
      ("Trucks restock the supermarkets every morning.", "Los camiones ____ los supermercados cada mañana.", "abastecen", "The trucks **supply** the supermarkets every morning."),
      ("Before the snowstorm, villagers stocked up on firewood and food.", "Antes de la nevada, los vecinos se ____ de leña y comida.", "abastecieron", "Before the snowfall, the villagers **stocked up** on firewood and food."),
      ("The aqueduct kept the city in water for centuries.", "El acueducto ____ de agua a la ciudad durante siglos.", "abasteció", "The aqueduct **supplied** the city with water for centuries.")])
item("estipular", "I099JDJx", "estipular algo / que... · lo estipulado · el plazo estipulado",
     "≠ **disponer**: ordenar (una autoridad); disponer de = tener",
     [("The lease sets a two-year minimum stay.", "El contrato ____ una permanencia mínima de dos años.", "estipula", "The contract **stipulates** a minimum two-year term."),
      ("They paid within the deadline written into the contract.", "Pagaron dentro del plazo ____.", "estipulado", "They paid within the **stipulated** deadline."),
      ("The deal set the price at two million.", "En el acuerdo se ____ un precio de dos millones.", "estipuló", "The agreement **stipulated** a price of two million."),
      ("That's not what the two of you wrote into the contract.", "Eso no es lo que ____ en el contrato que firmamos.", "estipulamos", "That's not what we **stipulated** in the contract we signed.")])
item("disponer", "IBTFGsFl", "disponer de algo (tener) · disponer que/algo (ordenar) · disponerse a (estar a punto de)",
     "≠ **estipular**: fijar una condición por escrito en un acuerdo",
     [("Flat listing: it has two bathrooms and a terrace.", "El piso ____ de dos baños y terraza.", "dispone", "The flat **has** two bathrooms and a terrace."),
      ("A decree ordered the borders closed.", "Un decreto ____ el cierre de las fronteras.", "dispuso", "A decree **ordered** the closure of the borders."),
      ("You don't have much time, so you'll be brief.", "No ____ de mucho tiempo, así que seré breve.", "disponemos", "We don't **have** much time, so I'll be brief."),
      ("She was about to leave when the phone rang.", "Se ____ a salir cuando sonó el teléfono.", "disponía", "She **was about** to leave when the phone rang.")])

# Discrimination: pair -> (card_id to repurpose, read card to archive, rule, variants[(s1, s2, a1, a2, en)])
D = [
 ("adjuntar", "acompañar", "uZ1J6ojG", "2w1HByVb",
  "**adjuntar** = añadir un archivo/documento · **acompañar** = ir o estar con alguien (o con algo: comida, música). *En cartas formales también se dice «se acompaña copia», pero en correos: adjuntar.*",
  [("Te ____ el billete en el correo.", "¿Me ____ al médico mañana?", "adjunto", "acompañas", "I'm attaching the ticket in the email. / Will you come with me to the doctor tomorrow?"),
   ("El pan sirve para ____ la sopa.", "No olvides ____ el justificante de pago.", "acompañar", "adjuntar", "Bread is for having with the soup. / Don't forget to attach the proof of payment."),
   ("Su madre lo ____ el primer día de colegio.", "____ las fotos en un archivo comprimido.", "acompañó", "Adjunté", "His mother went with him on the first day of school. / I attached the photos in a zip file.")]),
 ("acordar", "consensuar", "UYAtrY9c", "OTlIMSBv",
  "**acordar** = decidir algo juntos (rápido o no) · **consensuar** = llegar a algo que *todos* aceptan, tras deliberar.",
  [("Los 27 países tardaron dos años en ____ el texto.", "____ quedar a las ocho, ¿no?", "consensuar", "Acordamos", "The 27 countries took two years to reach consensus on the text. / We agreed to meet at eight, right?"),
   ("Mi socio y yo ____ repartir los beneficios a medias.", "La norma se ____ con sindicatos, patronal y Gobierno tras un año de diálogo.", "acordamos", "consensuó", "My partner and I agreed to split the profits. / The rule was agreed by unions, employers and government after a year of dialogue."),
   ("Es una decisión importante: hay que ____ con todo el claustro.", "El juez y los abogados ____ aplazar la vista.", "consensuarla", "acordaron", "It's an important decision: it has to be agreed with the whole faculty. / The judge and the lawyers agreed to postpone the hearing.")]),
 ("rescindir", "revocar", "zVlu1IQj", "UvuMeOse",
  "**rescindir** → un *contrato* o acuerdo · **revocar** → una *decisión, sentencia, permiso, orden o poder*.",
  [("El tribunal ____ la sentencia.", "La empresa ____ el contrato de alquiler del local.", "revocó", "rescindió", "The court overturned the ruling. / The company terminated the lease on the premises."),
   ("Me han ____ el permiso de residencia.", "Puedo ____ el contrato de telefonía sin penalización.", "revocado", "rescindir", "They've revoked my residence permit. / I can cancel the phone contract without a penalty."),
   ("La editorial ____ el contrato con el autor por incumplimiento.", "El Gobierno ____ el nombramiento del embajador.", "rescindió", "revocó", "The publisher terminated the author's contract for breach. / The government revoked the ambassador's appointment.")]),
 ("reembolsar", "indemnizar", "FDJL3Ezx", "xHHp3RB2",
  "**reembolsar** = devolver *lo que pagaste* · **indemnizar** = pagar *por un daño* (puede ser mucho más de lo que pagaste). Ojo: se reembolsa *algo*; se indemniza *a alguien*.",
  [("Le ____ el precio del billete.", "Además, lo ____ con 600 € por el retraso.", "reembolsaron", "indemnizaron", "They refunded him the ticket price. / They also compensated him with €600 for the delay."),
   ("La compañía tuvo que ____ a las familias de las víctimas.", "Si no está satisfecho, le ____ su dinero.", "indemnizar", "reembolsamos", "The company had to compensate the victims' families. / If you're not satisfied, we'll refund your money."),
   ("La empresa me ____ los gastos del viaje.", "El conductor culpable deberá ____ al herido.", "reembolsó", "indemnizar", "The company reimbursed my travel expenses. / The driver at fault will have to compensate the injured person.")]),
 ("fomentar", "promover", "tcuWPTsO", "gOtsr31m",
  "**fomentar** = hacer crecer poco a poco (hábitos, actitudes, un clima) · **promover** = impulsar activamente una iniciativa concreta (ley, campaña, consulta) o *ascender* a alguien. Se solapan en «fomentar/promover el turismo».",
  [("Este ambiente de trabajo ____ la creatividad.", "La ____ a jefa de departamento.", "fomenta", "promovieron", "This work environment fosters creativity. / They promoted her to head of department."),
   ("El alcalde ____ una consulta popular sobre el parque.", "¿Los videojuegos violentos ____ la agresividad?", "promovió", "fomentan", "The mayor initiated a referendum on the park. / Do violent video games encourage aggression?"),
   ("Ese diputado ____ la reforma de la ley electoral.", "Hablar con los niños sobre lo que leen ____ su comprensión.", "promovió", "fomenta", "That MP sponsored the electoral reform. / Talking with children about what they read fosters their comprehension.")]),
 ("eliminar", "descalificar", "xksW72ST", "imri4IqV",
  "**eliminar** = quitar; en competición, dejar fuera *por perder* · **descalificar** = expulsar *por romper las reglas*.",
  [("Lo ____ por dopaje.", "Lo ____ en semifinales: perdió 3-1.", "descalificaron", "eliminaron", "He was disqualified for doping. / He was knocked out in the semifinals: he lost 3–1."),
   ("____ tu cuenta si ya no la usas.", "El jurado ____ el cuadro porque el autor superaba la edad que exigían las bases.", "Elimina", "descalificó", "Delete your account if you don't use it anymore. / The jury disqualified the painting because the artist was over the age limit in the rules."),
   ("Los jueces ____ a la atleta por pisar la línea.", "Brasil fue ____ por Croacia en los penaltis.", "descalificaron", "eliminado", "The judges disqualified the athlete for stepping on the line. / Brazil was knocked out by Croatia on penalties.")]),
 ("emitir", "expedir", "TgWk5cln", "Jli8remR",
  "**emitir** = lanzar o difundir (programa, comunicado, luz, sonido, moneda) · **expedir** = extender un *documento oficial* (pasaporte, título, certificado).",
  [("La radio ____ el partido en directo.", "El consulado ____ visados en 48 horas.", "emite", "expide", "The radio broadcasts the match live. / The consulate issues visas within 48 hours."),
   ("¿Quién te ____ este certificado?", "La Casa Real ____ un comunicado esta mañana.", "expidió", "emitió", "Who issued you this certificate? / The Royal Household released a statement this morning."),
   ("Las luciérnagas ____ luz.", "La universidad tarda meses en ____ los títulos.", "emiten", "expedir", "Fireflies give off light. / The university takes months to issue diplomas.")]),
 ("requerir", "exigir", "A3nNz4WR", "cvmMwnD4",
  "**requerir** = necesitar (neutro; «se requiere» en requisitos) · **exigir** = pedir con firmeza, como un derecho, sin aceptar un no. «Se exige» también aparece en requisitos, pero suena más estricto.",
  [("Este trabajo ____ mucha concentración.", "Los vecinos le ____ al ayuntamiento que arregle la calle ya.", "requiere", "exigen", "This work requires a lot of concentration. / The residents are demanding that the council fix the street now."),
   ("¡____ hablar con mi abogado!", "Para el visado se ____ un seguro médico.", "Exijo", "requiere", "I demand to speak to my lawyer! / Health insurance is required for the visa."),
   ("El sindicato ____ una subida salarial inmediata.", "El proyecto ____ una inversión de dos millones.", "exige", "requiere", "The union demands an immediate pay rise. / The project requires an investment of two million.")]),
 ("proveer", "abastecer", "6ng16Zz1", "9amUqniJ",
  "**proveer** = dar a alguien lo que necesita para un fin (equipo, medios) · **abastecer** = suministrar de forma *regular* algo que se consume (agua, comida, energía, combustible).",
  [("El embalse ____ de agua a tres pueblos.", "La empresa ____ a sus empleados de un portátil.", "abastece", "provee", "The reservoir supplies three villages with water. / The company provides its employees with a laptop."),
   ("Los barcos ____ de combustible a la isla cada semana.", "Nos ____ de linternas por si se iba la luz.", "abastecen", "proveímos", "Ships supply the island with fuel every week. / We got ourselves flashlights in case the power went out."),
   ("El Estado debe ____ a los jueces de los medios necesarios.", "Antes del huracán, la gente se ____ de agua y conservas.", "proveer", "abasteció", "The state must provide judges with the necessary resources. / Before the hurricane, people stocked up on water and canned food.")]),
 ("estipular", "disponer", "eovbORF2", "H87mFwgq",
  "**estipular** = fijar una condición *por escrito, en un acuerdo* · **disponer** = *ordenar* (una autoridad); **disponer de** = tener disponible.",
  [("El contrato ____ una penalización por retraso.", "El hotel ____ de aparcamiento.", "estipula", "dispone", "The contract stipulates a late penalty. / The hotel has parking."),
   ("El juez ____ el ingreso en prisión del acusado.", "No cumplieron el plazo ____ en el acuerdo.", "dispuso", "estipulado", "The judge ordered the defendant to be jailed. / They didn't meet the deadline stipulated in the agreement."),
   ("Las partes ____ un precio fijo de 5.000 €.", "¿____ de unos minutos para hablar?", "estipularon", "Dispones", "The parties stipulated a fixed price of €5,000. / Do you have a few minutes to talk?")]),
]

def productive_content(lemma, i):
    it = P[lemma]; sit, frame, ans, en = it["contexts"][i]
    full = frame.replace("____", f"**{ans}**")
    return (f"*Situación:* {sit}\n\n{frame}\n---\n{full}\n\n*{it['construction']}*\n\n{it['contrast']}\n---\n{en}")

def discrim_content(d, i):
    a, b, _, _, rule, vs = d; s1, s2, a1, a2, en = vs[i]
    return (f"¿**{a}** o **{b}**? *(conjuga)*\n\n1. {s1}\n2. {s2}\n---\n"
            f"1. {s1.replace('____', f'**{a1}**')}\n2. {s2.replace('____', f'**{a2}**')}\n\n{rule}\n---\n{en}")

out = {"min_days": 21, "items": [], "archive": []}
for lemma, it in P.items():
    out["items"].append({"key": lemma, "kind": "productive", "card_id": it["card_id"], "level": "m1",
                         "variant": 0, "rotated_at": None,
                         "variants": [productive_content(lemma, i) for i in range(len(it["contexts"]))]})
for d in D:
    out["items"].append({"key": f"{d[0]}/{d[1]}", "kind": "discrimination", "card_id": d[2], "level": None,
                         "variant": 0, "rotated_at": None,
                         "variants": [discrim_content(d, i) for i in range(len(d[5]))]})
    out["archive"].append(d[3])
json.dump(out, open(os.path.join(HERE, "pilot.json"), "w"), ensure_ascii=False, indent=1)
print(len(out["items"]), "items;", len(out["archive"]), "to archive")
