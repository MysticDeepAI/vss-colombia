"""Lote 2 del paso 3: instituciones (Colombia, México, Argentina).

C2 para instituciones (tabla del plan): sitio oficial que fija país y ámbito nacional, y CORPES que confirma que
aparece en textos del país. La cita del sitio oficial es el título de la portada; el país lo fija el dominio
(gov.co, gob.mx, gob.ar) o el propio título.
"""
from common import *

DOM = {"CO": "dominio del Estado colombiano (gov.co)", "MX": "dominio del Gobierno de México (gob.mx)", "AR": "dominio del Estado argentino (gob.ar)"}

import csv as _c, os as _o
_M = list(_c.DictReader(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "master_list.csv"))))

def ok(i, forma, url, title, lemma=None, nota="", dom=None, extra=None, weak_corpes=False):
    cc = _M[i]["casilla"][:2]
    f = [official(url, title, dom or DOM[cc])]
    c = corpes(lemma, cc) if lemma else None
    if c and c["resultado"].startswith("C2: aparece") and not weak_corpes:
        f.append(c); st = ADM; mot = "Sitio oficial y CORPES."
    else:
        if c: f.append(c)
        st = ADM1
        mot = "Sitio oficial; " + ("CORPES no separa la institución de la palabra común." if weak_corpes else "sin cifra de CORPES (forma de varias palabras o no medida).")
    if extra: f += extra
    return dict(id=i, forma=forma, estado=st, motivo=(mot + " " + nota).strip(), fuentes=f)

def no(i, forma, estado, motivo, fuentes=None):
    return dict(id=i, forma=forma, estado=estado, motivo=motivo, fuentes=fuentes or [])

C4U = "El nombre incluye un lugar (ciudad, departamento, estado o región)."
D = [
# ---------------- Colombia ----------------
ok(23, "el SENA", "https://www.sena.edu.co", "Servicio Nacional de Aprendizaje – SENA", "SENA", dom="sitio del SENA (edu.co); el nombre dice 'Nacional'"),
ok(24, "la DIAN", "https://www.dian.gov.co", "Dirección de Impuestos y Aduanas Nacionales - DIAN", "DIAN"),
ok(138, "el Banco de la República", "https://www.banrep.gov.co", "| Banco de la República"),
ok(139, "Colpensiones", "https://www.colpensiones.gov.co", "Colpensiones", "Colpensiones"),
no(140, "la Contraloría", D_C3, "DAMER marca 'contraloría' también para México.",
   [damer("contraloría", "I.1.f. Mx, Gu, Ho, ES, Ni, CR, Pa, RD, Co, Ve, Ec, Pe, Bo, Ch, Py. Dependencia encargada d", "C3: falla, Mx.")]),
ok(141, "la Corte Constitucional", "https://www.corteconstitucional.gov.co", "CORTE CONSTITUCIONAL DE COLOMBIA"),
no(142, "la Defensoría del Pueblo", D_C3, "DAMER marca la locución también para Argentina.",
   [damer("defensoría", "b. ǁ ~ del pueblo. f. Pa, Co, Ve, Ec, Pe, Bo, Ar, Ur. Institución y cargo del defensor del", "C3: falla, Ar.")]),
ok(143, "el Agustín Codazzi", "https://www.igac.gov.co", "Bienvenido | Instituto Geográfico Agustín Codazzi"),
ok(144, "el DANE", "https://www.dane.gov.co", "DANE - Inicio", "DANE"),
ok(145, "el ICA", "https://www.ica.gov.co", "Instituto Colombiano Agropecuario - ICA", "ICA", nota="Ica es también una ciudad del Perú; revisar con el marco."),
ok(146, "el IDEAM", "https://www.ideam.gov.co", "| Instituto de Hidrología, Meteorología y Estudios Ambientales", "IDEAM"),
ok(147, "el INPEC", "https://www.inpec.gov.co", "Inicio - INPEC", "INPEC"),
ok(148, "el Invima", "https://www.invima.gov.co", "Instituto Nacional de Vigilancia de Medicamentos y Alimentos | Invima", "Invima"),
ok(149, "el Invías", "https://www.invias.gov.co", "Portal Invías - Colombia", "Invías"),
no(150, "la Fiscalía", PEND, "Nombre genérico (también hay una Fiscalía General en México); falta comprobar C3 con una fuente."),
ok(151, "Fogafín", "https://www.fogafin.gov.co", "Fogafín | Entidad que protege los ahorros de los colombianos | Fogafin", "Fogafín"),
no(152, "Fonvivienda", PEND, "No se abrió el sitio oficial."),
ok(153, "el ICBF", "https://www.icbf.gov.co", "Inicio | Portal ICBF - Instituto Colombiano de Bienestar Familiar ICBF", "ICBF"),
no(154, "Instituto Colombiano de Bienestar Familiar (ICBF)", DUP, "Es el ICBF (id 153); el nombre largo además falla C4 ('Colombiano')."),
no(155, "Instituto Nacional de Cultura (MINCULTURA)", D_C2, "El nombre no corresponde a una entidad: MinCultura es un ministerio."),
no(156, "Instituto Nacional de Deportes (COLDEPORTES)", D_C2, "El nombre no corresponde a una entidad vigente con ese nombre."),
ok(157, "Medicina Legal", "https://www.medicinalegal.gov.co", "Inicio - Instituto Nacional de Medicina Legal y Ciencias Forenses"),
no(158, "el INM (Metrología)", D_C3, "La sigla INM también nombra al Instituto Nacional de Migración de México (id 339)."),
no(159, "INRENA", D_C2, "No es una entidad colombiana."),
ok(160, "el INS", "https://www.ins.gov.co", "INS Colombia"),
no(161, "COTELCO", D_C2, "Es un gremio hotelero, no un instituto público."),
no(162, "INURBE", D_C2, "Entidad liquidada; no tiene sitio oficial vigente."),
ok(163, "la ADRES", "https://www.adres.gov.co", "ADRES — Administradora de los Recursos del Sistema General de Seguridad Social en Salud", "ADRES"),
ok(164, "la Aerocivil", "https://www.aerocivil.gov.co", "Aeronáutica Civil", "Aerocivil"),
ok(165, "la ANI", "https://www.ani.gov.co", "Inicio - Portal Institucional ANI", "ANI", weak_corpes=True),
ok(166, "la ESAP", "https://www.esap.edu.co", "Inicio - Escuela Superior de Administración Pública", "ESAP", dom="sitio de la ESAP (edu.co)"),
no(167, "la Superfinanciera", PEND, "El sitio oficial no cargó en el navegador."),
ok(168, "la Supersalud", "https://www.supersalud.gov.co", "Supersalud | Superintendencia Nacional de Salud", "Supersalud"),
ok(169, "la Superservicios", "https://www.superservicios.gov.co", "| Superintendencia Servicios Públicos Domiciliarios"),
no(170, "la Supersociedades", PEND, "El sitio oficial dio error de certificado en el navegador."),
ok(171, "la UGPP", "https://www.ugpp.gov.co", "UGPP: Unidad de Gestión Pensional y Parafiscales | Gobierno de Colombia", "UGPP"),
ok(172, "la UNP", "https://www.unp.gov.co", "Unidad Nacional de Protección – UNP", "UNP"),
dict(id=173, forma="la Personería", estado=ADM, motivo="DAMER marca 'personería' (oficina del personero) solo para Colombia; CORPES. La locución 'personería jurídica' (Mx, Ar) no cuenta para un cue de una palabra, pero conviene que el marco no la evoque.",
     fuentes=[damer("personería", "2.Co. Oficina del personero.", "C2: Co marcado. C3: el lema solo tiene Co."), corpes("Personería", "CO")]),
no(174, "la Procuraduría", D_C3, "DAMER marca 'procuraduría' también para México y Argentina.",
   [damer("procuraduría", "2.Mx, Gu, Co, Ec, Pe, Ar, Ur. Oficina del procurador general de la Nación.", "C3: falla, Mx y Ar.")]),
ok(175, "Prosperidad Social", "https://prosperidadsocial.gov.co", "Prosperidad Social - Gobierno de Colombia"),
ok(176, "la Registraduría", "https://www.registraduria.gov.co", "Registraduría Nacional del Estado Civil", "Registraduría"),
no(177, "la Superintendencia de Industria y Comercio", PEND, "El sitio redirige a la sede electrónica, cuyo título no nombra la entidad; falta otra página."),
] + [no(i, f, D_C4, C4U) for i, f in [(178, "Universidad de Antioquia"), (179, "Universidad de Cartagena"), (180, "Universidad de Córdoba"),
    (181, "Universidad de los Andes"), (182, "Universidad de Nariño"), (183, "Universidad de Pamplona"), (184, "Universidad del Cauca"),
    (185, "Universidad del Magdalena"), (186, "Universidad del Quindío"), (187, "Universidad del Tolima"), (188, "Universidad del Valle"),
    (190, "Universidad Industrial de Santander")]] + [
no(189, "Universidad Distrital Francisco José de Caldas", PEND, "'Caldas' es también un departamento; no se abrió el sitio."),
no(191, "Universidad Nacional de Colombia", D_C4, "Nombra el país."),
no(192, "Universidad Pedagógica Nacional", PEND, "Hay una universidad con el mismo nombre en México; falta fuente para C3."),
# ---------------- México ----------------
no(33, "la CFE", PEND, "El sitio (cfe.gob.mx) abrió con el título 'Home', que no nombra la entidad; falta otra página."),
ok(34, "el INE", "https://www.ine.mx", "Instituto Nacional Electoral – INE - Instituto Nacional Electoral", "INE", dom="sitio del INE (ine.mx)"),
ok(35, "la CURP", "https://www.gob.mx/curp/", "CURP | Trámites | gob.mx", "CURP", nota="Es una clave de registro, no un organismo: el paso 6 decide si cuenta como institución."),
no(36, "Fonacot", PEND, "gob.mx/fonacot dio 404; falta el sitio propio."),
ok(37, "la Profeco", "https://www.gob.mx/profeco", "Procuraduría Federal del Consumidor | Gobierno | gob.mx", "Profeco"),
ok(38, "la Condusef", "https://www.gob.mx/condusef", "Comisión Nacional para la Protección y Defensa de los Usuarios de Servicios Financieros | Gobierno | gob.mx", "Condusef"),
ok(39, "la SEP", "https://www.gob.mx/sep", "Secretaría de Educación Pública | Gobierno | gob.mx", "SEP"),
no(40, "Telecomm", D_C2, "gob.mx/telecomm redirige a 'Financiera para el Bienestar': la entidad cambió de nombre.",
   [official("https://www.gob.mx/finabien", "Financiera para el Bienestar | Gobierno | gob.mx", "redirección desde gob.mx/telecomm")]),
ok(314, "Bancomext", "https://www.gob.mx/bancomext", "Banco Nacional de Comercio Exterior, S.N.C. | Gobierno | gob.mx", "Bancomext"),
ok(315, "Banobras", "https://www.gob.mx/banobras", "Banco Nacional de Obras y Servicios Públicos, S.N.C. | Gobierno | gob.mx", "Banobras"),
ok(316, "Banxico", "https://www.banxico.org.mx", "Banxico, banco central, Banco de México", "Banxico", dom="sitio del banco central (banxico.org.mx)", nota="El título dice 'Banco de México', pero el cue es 'Banxico'."),
ok(317, "Capufe", "https://www.gob.mx/capufe", "Caminos y Puentes Federales | Gobierno | gob.mx", "Capufe"),
no(318, "la CNDH", PEND, "No se abrió el sitio oficial."),
no(319, "la CNH", PEND, "No se abrió el sitio oficial."),
no(320, "la CONANP", PEND, "No se abrió el sitio oficial."),
no(321, "Comisión Nacional del Agua (CONAGUA)", DUP, "Es Conagua (id 323)."),
no(322, "la CDI", D_C2, "La entidad ya no existe con ese nombre."),
ok(323, "la Conagua", "https://www.gob.mx/conagua", "Comisión Nacional del Agua | Gobierno | gob.mx", "Conagua"),
no(324, "Diconsa", PEND, "No se abrió el sitio; la entidad cambió de nombre."),
no(325, "el Cinvestav", PEND, "No se abrió el sitio oficial."),
no(326, "el Conalep", PEND, "gob.mx/conalep redirige a portal.conalep.edu.mx, que respondió 401."),
no(327, "el Coneval", PEND, "No se abrió el sitio oficial."),
ok(328, "el DIF", "https://www.gob.mx/difnacional", "Sistema Nacional DIF | Gobierno | gob.mx", "DIF"),
no(329, "el Imcine", PEND, "gob.mx/imcine dio 404."),
ok(330, "el IMPI", "https://www.gob.mx/impi", "Instituto Mexicano de la Propiedad Industrial | Gobierno | gob.mx", "IMPI"),
ok(331, "el Inapam", "https://www.gob.mx/inapam", "Instituto Nacional de las Personas Adultas Mayores | Gobierno | gob.mx", "Inapam"),
ok(332, "el IPAB", "https://www.gob.mx/ipab", "Instituto para la Protección al Ahorro Bancario | Gobierno | gob.mx", "IPAB"),
ok(333, "Fonatur", "https://www.gob.mx/fonatur", "Fondo Nacional de Fomento al Turismo | Gobierno | gob.mx", "Fonatur"),
no(334, "ISSTE (ISSSTE)", DUP, "El ISSSTE ya está en el núcleo (MX09)."),
ok(335, "el INAH", "https://www.inah.gob.mx", "Bienvenidos al INAH", "INAH"),
no(336, "el INBAL", PEND, "No se abrió el sitio oficial."),
ok(337, "el INEGI", "https://www.inegi.org.mx", "Instituto Nacional de Estadística y Geografía (INEGI)", "INEGI", dom="sitio del INEGI (inegi.org.mx)"),
no(338, "Inmujeres", PEND, "No se abrió el sitio oficial."),
no(339, "el INM (Migración)", D_C3, "La sigla INM también nombra al Instituto Nacional de Metrología de Colombia (id 158)."),
no(340, "el INAI", D_C3, "La sigla INAI también nombra al Instituto Nacional de Asuntos Indígenas de Argentina (id 511)."),
ok(341, "el IPN", "https://www.ipn.mx", "Instituto Politécnico Nacional, ciencia, innovación | IPN Oficial", "IPN", dom="sitio del IPN (ipn.mx)"),
ok(342, "la Conade", "https://www.gob.mx/conade", "Comisión Nacional de Cultura Física y Deporte | Gobierno | gob.mx", "Conade"),
ok(343, "la Conafor", "https://www.gob.mx/conafor", "Comisión Nacional Forestal | Gobierno | gob.mx", "Conafor"),
ok(344, "la Conaliteg", "https://www.gob.mx/conaliteg", "Comisión Nacional de Libros de Texto Gratuitos | Gobierno | gob.mx", "Conaliteg"),
no(345, "la Conavi", PEND, "No se abrió el sitio oficial."),
no(346, "la Prodecon", PEND, "No se abrió el sitio oficial."),
no(347, "Liconsa", PEND, "No se abrió el sitio; la entidad cambió de nombre."),
ok(348, "Nafin", "https://www.gob.mx/nafin", "Nacional Financiera | Gobierno | gob.mx", "Nafin"),
no(349, "Pemex", PEND, "gob.mx/pemex dio 404; falta el sitio propio."),
no(350, "Petróleos Mexicanos (PEMEX)", DUP, "Es Pemex (id 349); el nombre largo además falla C4 ('Mexicanos')."),
no(351, "Sepomex", PEND, "No se abrió el sitio; el servicio usa hoy otro nombre."),
ok(352, "la UNAM", "https://www.unam.mx", "UNAM | Portal UNAM", "UNAM", dom="sitio de la UNAM (unam.mx)", nota="La sigla contiene 'México' (como IMSS en el núcleo)."),
] + [no(i, f, D_C4, C4U) for i, f in [(353, "Universidad Autónoma de Baja California (UABC)"), (354, "Universidad Autónoma de Campeche (UAC)"),
    (355, "Universidad Autónoma de Chiapas (UNACH)"), (356, "Universidad Autónoma de Chihuahua (UACH)"), (357, "Universidad Autónoma de Guadalajara (UAG)"),
    (358, "Universidad Autónoma de Nuevo León (UANL)"), (359, "Universidad Autónoma de Querétaro (UAQ)"), (360, "Universidad Autónoma de San Luis Potosí (UASLP)"),
    (361, "Universidad Autónoma de Sinaloa (UAS)"), (362, "Universidad Autónoma de Tamaulipas (UAT)"), (363, "Universidad Autónoma de Yucatán (UADY)"),
    (364, "Universidad Autónoma de Zacatecas (UAZ)")]] + [
no(365, "la UAM", PEND, "No se abrió el sitio oficial."),
no(366, "Universidad Nacional Autónoma de México (UNAM)", DUP, "Es la UNAM (id 352); el nombre largo además falla C4."),
# ---------------- Argentina ----------------
ok(59, "la ARCA", "https://www.arca.gob.ar", "ARCA | Portal principal", "ARCA", weak_corpes=True),
ok(60, "el Conicet", "https://www.conicet.gov.ar", "CONICET | Organismo dedicado a la promoción de la ciencia y la tecnología en la Argentina.", "CONICET"),
no(61, "el CBC", PEND, "No se abrió el sitio oficial."),
no(62, "IOMA", PEND, "Obra social de la provincia de Buenos Aires: ámbito provincial; no se abrió el sitio."),
no(63, "la VTV", PEND, "Es un trámite de cada jurisdicción, no un organismo nacional; no se abrió fuente."),
ok(64, "la ANMAT", "https://www.argentina.gob.ar/anmat", "ANMAT | Argentina.gob.ar", "ANMAT"),
no(497, "AySA", PEND, "No se abrió el sitio oficial."),
ok(498, "el Banco Nación", "https://www.bna.com.ar/Personas", "Banco de la Nación Argentina", dom="el título nombra el país"),
no(499, "el DNI", PEND, "Documento, no organismo; no se abrió fuente."),
ok(500, "el ENACOM", "https://www.enacom.gob.ar", "Ente Nacional de Comunicaciones", "ENACOM"),
no(501, "el ENARGAS", PEND, "argentina.gob.ar/enargas dio 404; el ente se fusionó (la página del ENRE dice 'ENReGE')."),
no(502, "el ENRE", PEND, "La página oficial se titula 'ENReGE - Electricidad (ex ENRE)': el nombre cambió.",
   [official("https://www.argentina.gob.ar/enre", "ENReGE - Electricidad (ex ENRE)", DOM["AR"])]),
ok(503, "el INAES", "https://www.argentina.gob.ar/capital-humano/inaes", "Instituto Nacional de Asociativismo y Economía Social | Argentina.gob.ar", "INAES"),
no(504, "el INAMU", PEND, "No se abrió el sitio oficial."),
ok(505, "el INCUCAI", "https://www.argentina.gob.ar/salud/incucai", "INCUCAI | Argentina.gob.ar", "INCUCAI"),
ok(506, "el INTI", "https://www.argentina.gob.ar/inti", "Instituto Nacional de Tecnología Industrial | Argentina.gob.ar", "INTI"),
ok(507, "el Senasa", "https://www.argentina.gob.ar/senasa", "Senasa | Argentina.gob.ar", "SENASA"),
ok(508, "Gendarmería", "https://www.argentina.gob.ar/gendarmeria", "Gendarmería Nacional Argentina", "Gendarmería",
   extra=[damer("gendarmería", "I.1.f. Py, Ar. Cuerpo del ejército encargado del control y vigilancia de las fronteras ter", "C2: Ar marcado. C3: las otras acepciones son Ch y Bo.")]),
ok(509, "el INCAA", "https://www.incaa.gob.ar", "INCAA – Instituto Nacional de Cine y Artes Audiovisuales", "INCAA"),
ok(510, "el INDEC", "https://www.indec.gob.ar", "INDEC: Instituto Nacional de Estadística y Censos de la República Argentina", "INDEC"),
no(511, "el INAI (Asuntos Indígenas)", D_C3, "La sigla INAI también nombra un instituto de México (id 340)."),
no(512, "Instituto Nacional de Estadística y Censos (INDEC)", DUP, "Es el INDEC (id 510)."),
no(513, "el INAP", PEND, "No se abrió el sitio oficial."),
no(514, "el INPI", PEND, "Hay un INPI en México (pueblos indígenas); falta fuente para C3."),
] + [no(i, f, D_C2, "No existe una entidad con ese nombre en el Estado argentino (LatamGPT).") for i, f in [
    (515, "Instituto Nacional de Tecnología Aeroespacial (INTAero)"), (517, "Instituto Nacional de Tecnología de la Información y las Comunicaciones (INTIC)"),
    (518, "Instituto Nacional de Tecnología Minera (INTM)"), (519, "Instituto Nacional de Tecnología Nuclear (INTN)"), (520, "Instituto Nacional de Tecnología Pesquera (INTP)"),
    (521, "Instituto Nacional de Tecnología Química (INTQ)"), (522, "Instituto Nacional de Tecnología Textil (INTT)")]] + [
no(516, "Instituto Nacional de Tecnología Agropecuaria (INTA)", DUP, "Es el INTA (id 524)."),
no(523, "el INV", PEND, "No se abrió el sitio oficial."),
ok(524, "el INTA", "https://www.argentina.gob.ar/inta", "Instituto Nacional de Tecnología Agropecuaria | Argentina.gob.ar", "INTA"),
ok(525, "la ACUMAR", "https://www.acumar.gob.ar", "ACUMAR – Autoridad de Cuenca Matanza Riachuelo", "ACUMAR", nota="La sigla esconde el nombre de una cuenca (Matanza Riachuelo); revisar C4 con el marco."),
no(526, "la AFIP", PEND, "Reemplazada por ARCA en 2024; el nombre sigue en uso, pero no se abrió fuente."),
ok(527, "la ANAC", "https://www.argentina.gob.ar/anac", "Administración Nacional de Aviación Civil | Argentina.gob.ar", "ANAC"),
ok(528, "la CNRT", "https://www.argentina.gob.ar/transporte/cnrt", "Comisión Nacional de Regulación del Transporte | Argentina.gob.ar", "CNRT"),
no(529, "la CONEAU", PEND, "coneau.gob.ar mostró una página de espera ('One moment, please...') y no cargó."),
ok(530, "la SIGEN", "https://www.argentina.gob.ar/sigen", "Sindicatura General de la Nación | Argentina.gob.ar", "SIGEN"),
ok(531, "Migraciones", "https://www.argentina.gob.ar/migraciones", "Migraciones | Argentina.gob.ar", "Migraciones", weak_corpes=True, nota="Nombre genérico."),
ok(532, "Prefectura", "https://www.argentina.gob.ar/prefecturanaval", "Prefectura Naval Argentina | Argentina.gob.ar", "Prefectura", weak_corpes=True, nota="DAMER marca 'prefectura' solo para Ec, Pe, Bo y Ch (C3 pasa)."),
ok(533, "el Renaper", "https://www.argentina.gob.ar/interior/renaper", "Renaper | Argentina.gob.ar", "RENAPER"),
ok(534, "la UBA", "https://www.uba.ar", "Universidad de Buenos Aires", "UBA", dom="sitio de la UBA (uba.ar)", nota="La sigla contiene 'Buenos Aires' (como IMSS en el núcleo)."),
no(535, "Universidad de Buenos Aires", DUP, "Es la UBA (id 534); el nombre largo además falla C4."),
] + [no(i, f, D_C4, C4U) for i, f in [(536, "Universidad Nacional de Cuyo"), (537, "Universidad Nacional de Córdoba"), (538, "Universidad Nacional de Entre Ríos"),
    (539, "Universidad Nacional de Jujuy"), (540, "Universidad Nacional de La Pampa"), (541, "Universidad Nacional de La Plata"), (542, "Universidad Nacional de Misiones"),
    (543, "Universidad Nacional de Rosario"), (544, "Universidad Nacional de Salta"), (545, "Universidad Nacional de San Juan"), (546, "Universidad Nacional de San Luis"),
    (547, "Universidad Nacional de Santiago del Estero"), (548, "Universidad Nacional de Tierra del Fuego"), (549, "Universidad Nacional de Tucumán")]] + [
ok(550, "Vialidad Nacional", "https://www.argentina.gob.ar/transporte/vialidad-nacional", "Vialidad Nacional | Argentina.gob.ar"),
ok(551, "YPF", "https://ypf.com", "Home - YPF", "YPF", dom="sitio de YPF (ypf.com); el título no nombra el país", weak_corpes=True),
]
