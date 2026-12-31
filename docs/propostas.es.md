# Infraestructura Financiera Programable — Propuestas para el Debate Público

> ## Nota inicial — ideas abiertas a la aplicación y a la implementación
>
> Las ideas reunidas en este documento fueron enviadas originalmente como propuestas al **piloto del Drex**, la plataforma de moneda digital del Banco Central do Brasil, y ahora se publican para **debate público**.
>
> **Cualquier país, gobierno, banco central, órgano público o regulador, institución o empresa puede aplicar e implementar estas ideas — en su totalidad o en parte, en lo que corresponda a su competencia y a su ordenamiento jurídico — adaptándolas a su propia realidad, sin necesidad de autorización de nadie.** Se ofrecen al debate y al uso público: no pertenecen a un autor, a un órgano o a un país, y ningún capítulo debe ser leído como dirigido exclusivamente a Brasil, aunque varios ejemplos partan de la experiencia brasileña del Pix y del Drex.

## Preámbulo

Las ideas reunidas en este documento fueron formuladas originalmente y enviadas como propuestas al piloto del Drex, la plataforma de moneda digital del Banco Central do Brasil, en el contexto de los debates sobre la modernización del sistema financiero brasileño y del éxito del Pix como infraestructura pública de pagos instantáneos.

Ahora se publican, reunidas, organizadas y perfeccionadas, con una finalidad más amplia: **servir al debate público**. Ninguna de ellas está dirigida a una autoridad específica, y ninguna depende de un único país o institución. En lo que corresponda, cada propuesta puede ser adoptada, adaptada o criticada por **cualquier país, órgano público, banco central, regulador, institución financiera o empresa**, respetados el ordenamiento jurídico local y las competencias de cada ente.

Este documento no tiene autor identificado y no representa la posición oficial de ninguna institución. Es una contribución abierta: textos, diseños de sistema y hojas de ruta de implementación se ofrecen para discusión, prueba y perfeccionamiento colectivo. Donde una propuesta dependa de una ley, de un regulador específico o de una infraestructura que aún no existe, eso se dice expresamente — porque una idea solo contribuye al debate cuando sus límites son tan claros como sus promesas.

## Principios comunes

Cinco principios atraviesan todas las propuestas:

1. **Verificabilidad.** Todo documento, título, comprobante o registro financiero relevante debe poder ser comprobado por quien depende de él, sin depender de la palabra de quien lo emitió.
2. **Registro confiable y, cuando corresponda, inmutable.** Los registros distribuidos (blockchain/DLT) y las firmas digitales cualificadas deben sustituir a los archivos fácilmente adulterables siempre que la integridad del registro sea el bien jurídico protegido.
3. **Desintermediación selectiva.** Los intermediarios deben ser eliminados donde solo añaden costo y fricción, y mantenidos donde ejercen una función real de gestión de riesgo, crédito o protección al usuario. Desintermediar no es un fin en sí mismo: es un medio para reducir costos sin transferir riesgos ocultos al eslabón más débil.
4. **Inclusión y proporcionalidad.** Ninguna innovación puede excluir a quien no tiene un smartphone reciente, conectividad estable o familiaridad digital. Toda solución debe prever un canal alternativo, límites proporcionales al riesgo e implantación gradual.
5. **Implementación por fases, con pilotos medibles.** Ninguna propuesta debe nacer obligatoria y universal. El camino correcto es: estudio, piloto controlado, evaluación pública de resultados, expansión gradual y, solo entonces, eventual obligatoriedad.

---

## 1. Comprobantes bancarios verificables: firma digital y código QR

**El problema.** Los comprobantes de transferencia y de pago circulan hoy, en gran parte, como imágenes o PDF fácilmente editables. Casos ampliamente divulgados de comprobantes falsificados — usados, por ejemplo, para simular donaciones y pagos que nunca ocurrieron — muestran la gravedad de la falla: quien recibe un comprobante, en general, no tiene un medio práctico de comprobar si la operación existió. El fraude perjudica a terceros de buena fe, corroe la confianza en el sistema de pagos y viola el principio de la buena fe objetiva (art. 422 del Código Civil brasileño) que debe regir las relaciones económicas.

**La propuesta.** Todo comprobante de operación financiera emitido por una institución autorizada debe contener: (i) firma digital cualificada de la institución emisora, que garantice autenticidad e integridad; y (ii) un código QR (o identificador equivalente) que permita a cualquier interesado verificar, en un canal oficial de la institución o en un servicio de verificación regulado, si esa operación existe, con valor, fecha y partes correspondientes — exhibiendo solo los datos necesarios para la comprobación, y nada más que eso.

**Cómo funciona.** La verificación no expone la cuenta de nadie: el código lleva un identificador opaco y una firma; el servicio de verificación responde solo "coincide / no coincide" para los datos presentados por quien consulta (valor, fecha, beneficiario). Es el mismo modelo ya usado para verificar la autenticidad de documentos judiciales y de facturas electrónicas.

**Por qué el documento actual no hace prueba — y el firmado sí.** El comprobante de hoy se entrega en papel térmico, que se borra con el tiempo, o en PDF sin firma, editable por cualquier persona: impugnado en juicio, se encuadra en la regla débil de las reproducciones (en Brasil, CPC/2015, art. 422, § 1º: la imagen impugnada exige autenticación electrónica que el cliente no tiene, porque el banco no le dio ninguna). El comprobante firmado invierte la posición: la MP nº 2.200-2/2001, art. 10, § 1º, presume verdaderas, en relación con el signatario, las declaraciones de documento electrónico producido con certificación ICP-Brasil (regla civil correspondiente: Código Civil, art. 219); la Ley nº 14.063/2020, art. 4º, clasifica esa firma como calificada, la de mayor confiabilidad, y ya la exige en las emisiones de facturas electrónicas (art. 5º, § 2º, III); y el CPC, art. 411, II, considera auténtico el documento cuya autoría es identificada por medio legal de certificación, incluso electrónico. En el plano consumerista, el CDC garantiza información adecuada y clara (art. 6º, III) y la facilitación de la defensa de los derechos del consumidor, con inversión de la carga de la prueba cuando él sea hiposuficiente (art. 6º, VIII) — hiposuficiencia que, aquí, es técnica e informacional, pues todos los registros de la operación están del lado del banco; entregarle prueba verificable es resolver esa asimetría en el origen, y no en litigio.

**Verificación sin conexión y la lección de la factura fiscal.** La carga del QR debe ser firmada — datos esenciales, hash y firma — de modo que la conferencia pueda hacerse sin red y sin consultar al emisor, con la clave pública oficial de la institución; el canal en línea es un segundo canal (confirma, por ejemplo, que no hubo reversión), nunca el único camino de verificación. Es el diseño que Brasil ya opera en el documento fiscal: la NF-e/NFC-e es un XML firmado con ICP-Brasil y autorizado por la hacienda estatal, con clave de acceso de 44 dígitos impresa incluso en el documento auxiliar en papel (DANFE) y consulta pública abierta a cualquier persona. Si la venta de un bien exige comprobante firmado y verificable, el pago de ese bien no puede exigir menos. El papel, por fin, no excluye a nadie: el QR firmado impreso en el propio papel lo vuelve verificable, y la copia digital firmada puede reimprimirse sin pérdida — la prueba está en los bytes firmados, no en el soporte que se borra.

**Quién lo implementa y base legal indicativa.** El banco central, como regulador de los arreglos de pago (en Brasil, Ley nº 12.865/2013), puede imponer el estándar a los participantes; la validez de la firma electrónica cualificada ya está reconocida (en Brasil, MP nº 2.200-2/2001, que instituye la ICP-Brasil, y Ley nº 14.063/2020). La Ley de Acceso a la Información y el Código de Defensa del Consumidor refuerzan el deber de información clara y verificable.

**Riesgos y salvaguardas.** El principal riesgo es de privacidad: la verificación debe ser diseñada para no filtrar saldo, historial o datos innecesarios (minimización, en los términos de la LGPD — Ley nº 13.709/2018). Debe haber un canal de verificación accesible para quien no tiene smartphone (consulta por código alfanumérico en canal telefónico o presencial).

**Fases.** Piloto voluntario con las mayores instituciones; estandarización del formato; obligatoriedad gradual, comenzando por comprobantes de transferencias por encima de determinado valor y por operaciones usadas como prueba ante terceros.

## 2. Fin del papel: títulos de crédito exclusivamente electrónicos

**El problema.** Cheques físicos, duplicatas (títulos cambiarios) en papel y pagarés físicos concentran fraudes clásicas: falsificación, emisión sin fondos, robo de talonarios y emisión desenfrenada sin registro. Grandes crisis empresariales recientes evidenciaron otro lado del mismo problema: empresas capaces de emitir volúmenes de títulos y obligaciones muy por encima de su capacidad real, en un ambiente de baja visibilidad para acreedores y reguladores. El papel es, al mismo tiempo, frágil contra el fraude y opaco contra el abuso.

**La propuesta.** Cheques, duplicados, pagarés y demás títulos de crédito pasan a existir **exclusivamente en forma electrónica**, con: (i) emisión y circulación registradas en una registradora autorizada o en un registro central supervisado; (ii) autenticación fuerte del emisor y mecanismos de validación instantánea (incluido código QR); (iii) en el caso del cheque electrónico, garantía de liquidación diseñada de modo a eliminar la emisión sin provisión — por bloqueo previo de fondos o por garantía de la institución, conforme al modelo adoptado; y (iv) **límites prudenciales de emisión** vinculados a la capacidad financiera demostrable del emisor, análogos a los límites ya aplicados al crédito bancario.

**Quién lo implementa y base legal indicativa.** El banco central y el legislador, con los reguladores de mercado (en Brasil, CVM para valores mobiliarios). Brasil ya dio pasos en esa dirección: el duplicado escritural fue instituido por la Ley nº 13.775/2018 y reglamentado para registro en entidades autorizadas por el Banco Central — la propuesta generaliza y completa ese camino, incluyendo cheque y pagaré. La Ley del Cheque (Ley nº 7.357/1985) necesitaría una revisión legislativa.

**Riesgos y salvaguardas.** Exclusión digital de pequeños emisores (mitigar con canales asistidos y plazos largos de transición); concentración del registro en pocas registradoras (mitigar con interoperabilidad obligatoria y supervisión); y el riesgo de que límites de emisión mal calibrados ahoguen el crédito comercial legítimo (mitigar con límites basados en datos reales de facturación y revisión periódica).

**Fases.** Consolidación del duplicado escritural; cheque electrónico opcional y después exclusivo para personas jurídicas; transición final del papel con plazo amplio y campañas de inclusión.

## 3. Tarjeta Pix y terminales abiertos: pagar sin marcas de tarjetas

**El problema.** En el modelo tradicional de tarjetas, cada transacción atraviesa marcas, adquirentes, pasarelas y procesadoras, y cada eslabón cobra. El costo final recae sobre el comerciante y, incorporado a los precios, sobre el consumidor. Los comerciantes pagan además alquiler o tasas recurrentes por las máquinas de tarjetas. Beneficios como el vale de comida y el vale de alimentación sufren el mismo problema en grado extremo: tasas altas hacen que establecimientos rechacen las tarjetas, y la separación rígida entre "comida" y "alimentación" impide al trabajador usar el saldo donde realmente lo necesita.

**La propuesta.** Crear un **instrumento de pago nativo del Pix** — una tarjeta (y equivalentes) que mueve directamente la cuenta del usuario por la infraestructura pública de pagos instantáneos, sin marca ni adquirente tradicionales. De él derivan cuatro medidas:

1. **Formas físicas variadas:** además de la tarjeta, dispositivos vestibles y objetos con NFC — anillos, pulseras, colgantes — vinculados a la cuenta, para pagar por aproximación sin celular.
2. **Terminales abiertos:** especificación pública y abierta (open source) de terminal de recepción vía Pix, para que cualquier fabricante produzca máquinas vendidas una única vez, **sin tasa por transacción** cobrada por intermediario del arreglo.
3. **Beneficios flexibles:** los saldos de vale de comida y vale de alimentación recibidos en ese instrumento podrían ser usados en cualquier establecimiento de alimentación — restaurante o supermercado — eliminando la segmentación artificial que hoy perjudica al trabajador.
4. **Liquidación instantánea al comerciante**, por el valor íntegro, como ya ocurre en el Pix.

**Quién lo implementa y base legal indicativa.** El banco central detenta y regula el arreglo Pix (en Brasil, Reglamento del Pix, anexo a la Resolución BCB nº 1/2020) y puede crear el instrumento y la especificación abierta de terminales. La flexibilización de los vales depende de ley y del regulador del programa de alimentación del trabajador (en Brasil, Ley nº 14.442/2022 y normas del PAT), no del banco central aisladamente — este documento registra esa frontera de competencia para que el debate sea honesto.

**Riesgos y salvaguardas.** Un arreglo público dominante exige gobernanza transparente de costos: la infraestructura tiene costo real, que debe ser explicitado y financiado de forma clara, y no simplemente transferido. Los terminales abiertos exigen certificación de seguridad rigurosa para no convertirse en vector de fraude. La aceptación debe comenzar voluntaria y por incentivos, no por coerción.

**Fases.** Especificación abierta y certificación de terminales; piloto del instrumento con instituciones voluntarias; integración gradual de los beneficios, condicionada a la modificación legal que corresponda.

## 4. Un solo instrumento para todas las cuentas: agregación y bloqueo unificado

**El problema.** Quien tiene cuentas en varios bancos lleva varias tarjetas, varias aplicaciones y, en caso de robo, necesita bloquear cada instrumento por separado, banco a banco, mientras el perjuicio avanza.

**La propuesta.** Sobre la infraestructura de **Open Finance** (compartición consentida de datos e iniciación de pagos), crear: (i) un **panel unificado** — público o privado, siempre que sea regulado — en el que el usuario ve saldos y mueve todas sus cuentas; (ii) la posibilidad de que un **único instrumento de pago** (la tarjeta del capítulo anterior, o cualquier tarjeta) dirija cada compra a la cuenta elegida, o la distribuya entre cuentas conforme a una regla definida por el usuario; y (iii) un **bloqueo unificado**: un único comando — en el panel, por teléfono o en cualquier institución participante — bloquea inmediatamente todas las tarjetas y credenciales de pago del usuario en todas las instituciones.

**Quién lo implementa y base legal indicativa.** El regulador del Open Finance (en Brasil, Resolución Conjunta nº 1/2020 y normas del Banco Central) y las instituciones participantes; el enrutamiento de pagos usa la iniciación de transacción de pago ya prevista en el Pix.

**Riesgos y salvaguardas.** La agregación concentra riesgo: el panel se convierte en un objetivo valioso. Se exigen autenticación fuerte, consentimiento granular y revocable, responsabilidad clara por transacciones no reconocidas y la regla de que ningún agregador pueda retener credenciales bancarias del usuario. El bloqueo unificado, a su vez, debe tener un desbloqueo igualmente seguro, para no convertirse en herramienta de persecución o de estafa.

**Fases.** Bloqueo unificado primero (medida de seguridad pura, de bajo riesgo sistémico); panel de consulta a continuación; enrutamiento multicuentas por último, tras pruebas de responsabilidad y de experiencia del usuario.

## 5. Comanda digital: consumo individual, transparente y sin filas

**El problema.** Bares, restaurantes, discotecas y salas de espectáculos que operan con cuentas físicas generan un repertorio conocido de conflictos: anotaciones erradas, pérdida de la cuenta con cobro de multa, cuentas colectivas impuestas a las mesas y largas filas de salida para comprobación y pago.

**La propuesta.** Una funcionalidad estandarizada en las aplicaciones de las instituciones financieras — o en billeteras interoperables — por la cual el cliente, al entrar en el establecimiento, realiza una **firma digital de ingreso**: un registro electrónico que lo vincula, individualmente, al consumo que haga. Cada ítem consumido aparece en tiempo real en la aplicación del cliente, con precio. Al final, el cliente paga por su propia aplicación y recibe un **código QR de liberación** para salir sin fila. La firma de ingreso funciona como reconocimiento electrónico de la obligación de pagar por lo que consuma, dando seguridad jurídica al establecimiento contra impagos, y al cliente, contra cobros indebidos.

**Quién lo implementa y base legal indicativa.** Se trata sobre todo de un estándar de mercado bajo supervisión del regulador de pagos; la validez de las declaraciones de voluntad y de los contratos electrónicos deriva del Código Civil y de la legislación de firmas electrónicas. La protección del consumidor (prohibición de multas abusivas por pérdida de la cuenta, ya reconocida en la jurisprudencia consumerista brasileña) se refuerza, y no se sustituye, con la solución digital.

**Riesgos y salvaguardas.** Nadie puede ser obligado a tener smartphone para frecuentar un establecimiento: el medio físico debe seguir disponible como alternativa. El registro de presencia genera un dato sensible de ubicación y hábito — debe ser minimizado, con plazo corto de retención y prohibición de uso para marketing sin consentimiento.

**Fases.** Estándar abierto de integración establecimiento–billeteras; adopción voluntaria por salas de espectáculos y discotecas (donde el dolor es mayor); expansión conforme a la aceptación.

## 6. Pagos por biometría: palma de la mano y rostro

**El problema y la oportunidad.** Pagar sin billetera, sin tarjeta y sin celular es técnicamente posible: los pagos por biometría de la palma y por reconocimiento facial ya operan a escala en países de Asia, incluso en máquinas expendedoras y en el transporte público. La biometría puede también agilizar el acceso a eventos y al transporte, eliminando filas de comprobación de entradas y documentos.

**La propuesta.** Crear, bajo regulación, una **credencial biométrica de pago opt-in**: el usuario registra, una única vez y con consentimiento expreso, un modelo biométrico (palma o rostro) vinculado a sus cuentas; en los establecimientos y servicios adherentes, paga o se identifica por la biometría, con confirmación proporcional al valor. Las bases biométricas ya existentes en el Estado (identificación civil y electoral) **no** deben ser simplemente abiertas por API a operadores privados: el diseño correcto es el de verificación federada, en el que el operador recibe solo "coincide / no coincide", sin acceso a la base.

**Quién lo implementa y base legal indicativa.** El regulador de pagos para el arreglo; el tratamiento de dato biométrico es tratamiento de dato personal sensible y exige base legal estricta, consentimiento específico e informe de impacto (en Brasil, LGPD, arts. 5º, II, y 11).

**Riesgos y salvaguardas — este es el capítulo en el que manda la cautela.** La biometría es irrevocable: una contraseña se filtra y se cambia; un rostro, no. Por eso: adhesión **siempre voluntaria**, con alternativa no biométrica garantizada y equivalente; almacenamiento preferentemente en modelo descentralizado o con modelos matemáticos (templates) protegidos y segregados por finalidad; prohibición de uso secundario (vigilancia, marketing, identificación masiva); límites de valor por transacción biométrica; y auditoría independiente. Sin esas condiciones, la propuesta no debe avanzar — la conveniencia no compensa la creación de una infraestructura de identificación universal reutilizable para fines ajenos al pago.

**Fases.** Pilotos cerrados (transporte público de una ciudad, eventos), evaluación de impacto publicada, expansión condicionada a resultados y a parecer de las autoridades de protección de datos.

## 7. Cámara de Compensación Multilateral de Deudas

**El problema.** Las deudas forman cadenas y ciclos invisibles: A debe a B, B debe a C, C debe a A. Cada uno espera cobrar para pagar, la liquidez queda trabada y la mora se propaga — aunque, en términos netos, parte de esas obligaciones podría simplemente cancelarse. Lo mismo ocurre entre empresas y el sector público, incluso con créditos judiciales contra el Estado (en Brasil, precatórios) que tardan años en convertirse en caja, mientras el mismo acreedor debe tributos o financiamientos.

**La propuesta.** Una **Cámara de Compensación Multilateral de Deudas**: ambiente regulado en el que personas, empresas e instituciones registran créditos y débitos exigibles y consienten en participar en rondas de compensación. Algoritmos identifican ciclos y cadenas y proponen la **compensación proporcional al valor nominal**, extinguiendo obligaciones por el menor valor común y liberando solo el saldo neto. Los créditos contra el sector público, incluidos los precatórios, podrían entrar como activo compensable contra débitos del mismo titular ante el sector público, dentro de los límites constitucionales y legales de cada crédito.

**Quién lo implementa y base legal indicativa.** La compensación es un instituto clásico del derecho privado (en Brasil, Código Civil, arts. 368 a 380), pero la compensación multilateral organizada exige ley o reglamento que discipline adhesión, exigibilidad de los créditos admitidos, sigilo y efectos ante terceros; la operación correspondería a una infraestructura de mercado autorizada y supervisada por el banco central y, conforme a los activos, por la CVM. Con precatórios, se respetan el orden cronológico y las reglas constitucionales propias (en Brasil, art. 100 de la Constitución) — la cámara no puede convertirse en un atajo que salte la fila constitucional.

**Riesgos y salvaguardas.** Créditos podridos o litigiosos no pueden contaminar la cámara: solo entran créditos líquidos, ciertos y admitidos por ambas partes o homologados. Existe el riesgo de que una compensación forzada disfrazada perjudique a acreedores que no adhirieron — por eso la adhesión es voluntaria y la compensación solo vincula a los participantes en cuanto a los créditos que ellos mismos inscribieron.

**Fases.** Piloto B2B en cadenas productivas delimitadas; módulo de compensación con el sector público; apertura gradual a personas físicas con créditos estandarizados.

## 8. Drex para cultura, filantropía y sorteos auditables

**El problema.** Los proyectos culturales tienen dificultad crónica para captar recursos; las campañas filantrópicas sufren con la desconfianza sobre el destino de las donaciones; las rifas y sorteos benéficos operan con poca o ninguna verificabilidad, lo que invita a desvíos y fraudes.

**La propuesta.** Usar una moneda digital de banco central (CBDC) — en Brasil, el Drex — y contratos inteligentes como riel común para tres aplicaciones:

1. **Captación cultural:** proyectos (películas, espectáculos, óperas, shows) emiten cuotas digitales registradas, adquiribles directamente por el público inversor, con derecho a retorno proporcional y auditable al desempeño del proyecto. El registro público del total captado y de las distribuciones elimina la caja negra entre productor e inversor.
2. **Filantropía rastreable:** donaciones registradas de punta a punta, con total recaudado y destino visibles para donantes y fiscalizadores, en paneles públicos de rendición de cuentas.
3. **Sorteos con aleatoriedad verificable:** el sorteo benéfico pasa a ser ejecutado por un mecanismo de aleatoriedad pública y auditable — por ejemplo, derivado de fuentes públicas imprevisibles combinadas en protocolo abierto (blockchain pública, código abierto), de modo que cualquier persona pueda comprobar, matemáticamente, que el resultado no fue manipulado.

**Quién lo implementa y base legal indicativa.** La plataforma de CBDC es del banco central; la oferta de cuotas con promesa de retorno es, por regla general, un valor mobiliario y depende del regulador de mercado (en Brasil, CVM, Ley nº 6.385/1976) — incluso en sus regímenes simplificados de crowdfunding de inversión. Los sorteos y la distribución de premios dependen de autorización legal específica (en Brasil, Ley nº 5.768/1971 y normas aplicables a las entidades benéficas). Este documento no propone eludir ninguno de esos regímenes: propone darles un riel más transparente.

**Riesgos y salvaguardas.** Una cuota cultural no es una aplicación segura: es inversión de riesgo, y debe ser vendida como tal, con límites por inversor no cualificado y advertencias claras. La rastreabilidad de donaciones debe preservar el anonimato del donante que lo desee (publicidad de los flujos del receptor, no de la identidad de quien dona).

**Fases.** Piloto filantrópico con entidades auditadas; sorteos benéficos autorizados en ambiente controlado; cuotas culturales dentro del régimen regulado de crowdfunding ya existente.

## 9. Tokenización y captación directa: empresas, acciones y fondos inmobiliarios

**El problema.** Captar recursos en el mercado de capitales es caro e intermediado: bancos, corredoras, depositarias y la propia infraestructura de bolsa cobran en cada etapa, lo que excluye a empresas menores y reduce el retorno del inversor. La negociación tiene horario, la liquidación tiene plazo y la distribución de rendimientos es un proceso burocrático.

**La propuesta.** Sobre la plataforma de CBDC y registros distribuidos regulados, permitir:

1. **Emisión tokenizada de participaciones:** empresas emiten cuotas o acciones en forma de tokens registrados, con la propiedad de cada inversor asentada en su billetera y los rendimientos (dividendos e intereses) distribuidos automáticamente por contrato inteligente, en la proporción exacta de la participación.
2. **Negociación extendida y liquidación inmediata:** los mercados regulados de activos tokenizados pueden operar en ventanas más amplias, con liquidación entrega-contra-pago atómica (el activo y el pago cambian de manos en el mismo instante, eliminando el riesgo de liquidación).
3. **Fondos inmobiliarios digitales:** fondos de inversión inmobiliaria con cuotas digitales registradas en DLT, dividendos pagados automáticamente en las cuentas de los cuotistas y gobernanza digital transparente — captación, asignación y desempeño visibles en tiempo real para los cuotistas.

**Quién lo implementa y base legal indicativa.** Este es, por excelencia, territorio del **regulador de valores mobiliarios** (en Brasil, la CVM), con el banco central proporcionando el riel de liquidación en CBDC. La propuesta **no** es eliminar la bolsa y las corredoras por decreto: es permitir que la emisión y la negociación tokenizadas compitan con el modelo actual bajo las mismas reglas de protección al inversor — quien desempeñe una función de infraestructura crítica sigue regulado, sea cual sea la tecnología. Ya existen experiencias de sandbox regulatorio de tokenización y deben ser el camino.

**Riesgos y salvaguardas.** Tokenizar no sanea un activo malo: un título podrido en blockchain sigue podrido. Se mantienen íntegros registro, auditoría, deberes de información y responsabilidad de los administradores. La liquidez del mercado secundario no nace de la tecnología — exige formadores de mercado y demanda real; las promesas de "liquidez instantánea" deben ser tratadas como publicidad engañosa cuando no haya mercado efectivo.

**Fases.** Expansión de los sandboxes de tokenización; fondos inmobiliarios tokenizados con administradores ya regulados; negociación extendida solo para clases de activos con profundidad comprobada.

## 10. Registro de seguros en plataforma digital pública

**El problema.** Las pólizas de seguro — sobre todo de vida — son documentos que el beneficiario muchas veces ni siquiera sabe que existen. Cuando el asegurado muere, las familias dejan de recibir indemnizaciones por desconocimiento, por burocracia o por dificultad para localizar la póliza, mientras el proceso de aviso y pago se arrastra por canales manuales.

**La propuesta.** Registrar las pólizas en un registro digital inmutable y consultable (en la plataforma de CBDC o en un registro interoperable supervisado), de modo que: (i) cada póliza tenga existencia verificable e íntegra; (ii) en el seguro de vida, registrado el fallecimiento en una base oficial, el sistema **notifique automáticamente a los beneficiarios** por sus aplicaciones bancarias o canales oficiales; y (iii) aprobada la regulación del siniestro, el pago se haga instantáneamente por la infraestructura de pagos (Pix).

**Quién lo implementa y base legal indicativa.** Los seguros son regulados por el órgano sectorial propio (en Brasil, SUSEP y CNSP, bajo el Decreto-Ley nº 73/1966), no por el banco central. Al banco central correspondería solo el riel de pago y, si fuera el caso, la plataforma de registro. La notificación automática depende de la integración con el registro civil de defunciones, con base legal y protección de datos.

**Riesgos y salvaguardas.** La notificación no puede preceder a la confirmación formal del fallecimiento ni exponer datos a quien no es beneficiario. El registro inmutable debe convivir con el derecho de rectificación de datos personales: se registra la prueba criptográfica (hash) y el estado actual, no datos personales grabados de forma irreversible en una cadena pública. La automatización no elimina el análisis del siniestro ni las hipótesis legales de negativa de cobertura — elimina solo el desconocimiento y la demora injustificada.

**Fases.** Registro consultable por el propio asegurado; consulta por beneficiarios; integración con el registro de defunciones en piloto con aseguradoras voluntarias.

## 11. Cuenta directa en el banco central y cuenta soberana de reserva

**El problema.** Todo el dinero electrónico del ciudadano está, hoy, como depósito en bancos comerciales: es un crédito contra un banco, sujeto — aunque con garantías como fondos garantes de depósitos, hasta ciertos límites — al riesgo de la institución. En crisis, la corrida a los bancos es racional desde el punto de vista individual y devastadora desde el punto de vista colectivo. Al mismo tiempo, el acceso a títulos públicos por el minorista pasa por intermediarios y tasas de custodia que la tecnología actual ya permitiría reducir.

**La propuesta — en dos capas que no se confunden:**

**Capa 1 — Cuenta de reserva en CBDC.** Permitir que personas y empresas mantengan saldo directamente en el banco central, en moneda digital oficial (Drex), como **reserva de valor**: ese saldo no se presta, no se apalanca y no rinde crédito a terceros — es dinero del banco central en forma digital, con la misma naturaleza que el papel moneda, solo que electrónico. Movimiento y conversión instantáneos por la infraestructura pública de pagos.

**Capa 2 — Cuenta Soberana integrada al Tesoro ("Pix Tesouro").** Integrar la cuenta minorista al ecosistema de identidad digital pública y a la plataforma de títulos públicos, formando una billetera soberana: saldo en CBDC y títulos públicos (incluido un título minorista vinculado a la tasa básica, de bajo valor mínimo y rescate casi continuo) en el mismo ambiente, **sin tasa de custodia de terceros para personas físicas**, con registro primario en un libro mayor bajo gestión pública. La billetera ofrece medios de pago propios — tarjeta con NFC, vestibles y, en las condiciones estrictas del capítulo 6, biometría — y el arreglo soberano debe ser aceptado en los terminales de pago del país, en condiciones reguladas.

**Quién lo implementa y base legal indicativa.** Una CBDC minorista directa exige, en la mayoría de los países, **ley** que defina naturaleza, límites y remuneración (en general, ninguna), además del diseño del banco central; la integración con títulos públicos es un acto conjunto con el Tesoro Nacional y el legislador presupuestario. No es una medida que un regulador tome solo — y este documento la presenta como propuesta de política pública, no como sugerencia administrativa.

**Riesgos y salvaguardas — el capítulo exige franqueza.** Una cuenta directa sin límites puede, en crisis, acelerar corridas bancarias digitales y vaciar el crédito bancario en tiempos normales, encareciendo el crédito para todos. Por eso el diseño internacional prudente incluye: **límites de saldo por persona** calibrados para la función de reserva y pago — no de inversión ilimitada; ausencia de remuneración o remuneración desestimulante por encima de cierta franja; conversión ordenada y comunicación clara en escenarios de estrés; y preservación del papel de los bancos en el crédito, que la cuenta soberana no sustituye. Con esos límites, la cuenta funciona como válvula de seguridad del ciudadano sin desmontar el sistema de crédito; sin ellos, se convierte ella misma en un riesgo sistémico. Este documento defiende la versión con límites.

**Fases.** Estudios públicos de impacto sobre crédito y estabilidad; piloto con límites bajos y público delimitado; expansión gradual condicionada a evidencias, con revisión periódica de los límites.

## 12. Registro de depósitos en efectivo y de comprobantes fiscales

**El problema.** El dinero en efectivo es el eslabón menos rastreable del sistema: depósitos en efectivo de origen dudoso, contabilidad paralela y ventas sin registro fiscal sustentan el lavado de dinero y el fraude contable, y dificultan hasta la verificación de obligaciones prudenciales de las propias instituciones.

**La propuesta.** (i) Los depósitos en efectivo por encima de límites proporcionales al riesgo pasan a generar **registro digital inmutable y comprobante verificable**, alimentando la supervisión y la contabilidad de las instituciones con datos íntegros; (ii) las operaciones comerciales generan **comprobante fiscal electrónico registrado** en infraestructura íntegra y auditable (DLT permisionada bajo gobernanza pública), vinculado a la transacción, de modo que la omisión o la adulteración de ventas deje un rastro detectable.

**Quién lo implementa y base legal indicativa.** La prevención del lavado es regida por ley específica y por la unidad de inteligencia financiera (en Brasil, Ley nº 9.613/1998 y COAF); los documentos fiscales electrónicos son competencia de las administraciones tributarias — en Brasil, la factura electrónica ya es una realidad consolidada, y la propuesta extiende su lógica de integridad, no crea un impuesto ni un registro nuevo de ciudadanos.

**Riesgos y salvaguardas.** La rastreabilidad financiera es poder, y el poder exige freno: los registros sirven a la supervisión y a la persecución de ilícitos **mediante los accesos y autorizaciones que la ley ya prevé** — no a la vigilancia generalizada de compras lícitas. Se registran pruebas de integridad y datos exigidos por ley, con minimización, sigilo fiscal preservado y pistas de auditoría sobre quién accede a qué. Límites de valor y proporcionalidad evitan gravar al pequeño comercio y a la economía informal en transición hacia la formalidad.

**Fases.** Perfeccionamiento de los registros de efectivo ya existentes; interoperabilidad entre fiscos y supervisión financiera; piloto de comprobante en DLT solo donde agregue integridad comprobable a lo que ya existe.

## 13. Infoproductos y financiamiento colectivo sin plataforma

**El problema.** Los creadores de productos digitales — cursos, e-books, suscripciones, streaming independiente — y las campañas de financiamiento colectivo pagan comisiones relevantes a plataformas que, en esencia, procesan el pago y exhiben una barra de progreso. El costo se traslada al consumidor y reduce el margen de quien produce, sobre todo de los independientes.

**La propuesta.** Un **protocolo abierto de venta y de recaudación con contratos inteligentes** sobre la CBDC: (i) para infoproductos, el pago libera automáticamente el acceso al contenido y transfiere el valor al creador, sin intermediario de pago más allá de la infraestructura pública; (ii) para financiamiento colectivo, un contrato estándar público registra contribuciones, exhibe en tiempo real el total y el porcentaje de la meta, y ejecuta reglas objetivas — por ejemplo, devolución automática si la meta mínima no se alcanza en el plazo. Todo con registros íntegros y auditables por cualquier participante.

**Quién lo implementa y base legal indicativa.** El riel es del banco central; la oferta pública de valores con promesa de retorno sigue bajo el regulador de mercado cuando caracterice un valor mobiliario; las donaciones y preventas siguen el derecho del consumidor y las normas de cada sector. El protocolo es abierto: las plataformas privadas pueden seguir existiendo y ofreciendo curaduría, descubrimiento y soporte — solo dejan de ser un peaje obligatorio del pago.

**Riesgos y salvaguardas.** Sin plataforma, desaparece también la protección que algunas ofrecen (mediación de disputas, curaduría contra estafas). El protocolo debe prever, por diseño: identidad verificada de quien recauda, reglas claras de reembolso exhibidas antes de la contribución, y distinción visible entre donación, preventa e inversión. El código del contrato estándar debe ser abierto y auditado.

**Fases.** Contrato estándar de recaudación con devolución automática; piloto con creadores y campañas benéficas; biblioteca pública de contratos auditados.

## 14. Consorcios con contratos inteligentes

**El problema.** El consorcio — autofinanciamiento colectivo para la adquisición de bienes, muy difundido en Brasil — depende de administradoras que cobran tasas de administración relevantes, con sorteos y asambleas cuya honradez el consorciado no puede verificar por su propia cuenta, y reglas cuya ejecución es opaca.

**La propuesta.** Plataforma de consorcios sobre CBDC y contratos inteligentes: los grupos pueden constituirse con reglas públicas e inmutables (valor de la cuota, plazo, criterios de sorteo y de puja), contribuciones y adjudicaciones registradas de forma transparente, y **sorteos ejecutados con la aleatoriedad verificable** descrita en el capítulo 8. La automatización reduce el costo operativo y, por lo tanto, la tasa de administración; la apertura para la constitución de grupos por diferentes administradores — y, en un diseño más avanzado, por comunidades con garantía contratada — amplía la competencia.

**Quién lo implementa y base legal indicativa.** En Brasil, los consorcios son regulados por el Banco Central (Ley nº 11.795/2008): es uno de los casos en que la competencia es directamente del regulador del sistema financiero. La garantía contra la mora del grupo sigue exigiendo fondo de reserva y, conforme al diseño, garantías reales — un contrato inteligente ejecuta una regla; no crea solvencia.

**Riesgos y salvaguardas.** Descentralizar la creación de grupos sin aflojar la supervisión es el punto crítico: las administradoras siguen autorizadas y responsables, los grupos siguen con fondo de reserva obligatorio y el contrato inteligente debe ser homologado. La mora de los participantes sigue existiendo — lo que cambia es la transparencia de la gestión y la verificabilidad de los sorteos.

**Fases.** Piloto con administradora autorizada y grupo delimitado; homologación de contratos estándar; apertura gradual.

## 15. Autenticidad de productos: registro de origen contra la falsificación

**El problema.** Bebidas premium adulteradas, artículos de lujo falsificados, piezas y productos regulados sin procedencia: la falsificación perjudica a los consumidores (incluso con riesgo para la salud), destruye marcas y alimenta la economía criminal. Hoy, el consumidor no tiene cómo verificar el origen de lo que compra.

**La propuesta.** Un **registro de autenticidad anclado en infraestructura pública de registro distribuido** (la plataforma de la CBDC o un registro interoperable): el fabricante atribuye a cada unidad o lote un identificador único cuya prueba criptográfica (hash) se registra en el momento de la producción. El producto lleva un código QR; al escanearlo, el consumidor verifica, en una aplicación oficial o abierta, origen, lote, fecha y cadena de distribución registrada — y, en la reventa de bienes de valor, el historial de transferencias. Informaciones de sostenibilidad y de cadena productiva (origen de insumos, certificaciones) pueden acompañar el registro, permitiendo una elección de consumo informada.

**Quién lo implementa y base legal indicativa.** Iniciativa típica de cooperación: la industria y el comercio minorista registran; el Estado proporciona o certifica la infraestructura de registro y el marco de defensa del consumidor y de propiedad industrial (en Brasil, Ley nº 9.279/1996 y Código de Defensa del Consumidor). No exige una ley nueva para comenzar: exige un estándar común y gobernanza.

**Riesgos y salvaguardas.** El registro prueba que *ese identificador* fue registrado por el fabricante — no impide, por sí solo, que un falsificador copie un QR válido para un producto falso. Mitigaciones: identificadores de uso verificable (el sistema detecta escaneos duplicados en lugares incompatibles), elementos físicos de seguridad combinados y canales de denuncia integrados. El registro tampoco puede convertirse en una barrera anticompetitiva contra pequeños productores: los costos de registro deben ser proporcionales y el estándar, abierto.

**Fases.** Pilotos en categorías de alto riesgo (bebidas premium, medicamentos de alto costo donde la regulación sectorial lo permita, autopartes); estándar abierto de verificación; expansión por adhesión sectorial.

## 16. Pagos dentro de los mensajeros: grupos, comunidades y condominios

**El problema.** La vida financiera colectiva del brasileño ocurre dentro de aplicaciones de mensaje: grupos de iglesias y comunidades recaudan para obras y acciones sociales; vecinos organizan colectas; condominios cobran tasas, votan y rinden cuentas — casi siempre con controles improvisados, planillas y comprobantes sueltos, sin transparencia para los participantes.

**La propuesta.** Una **API pública y regulada de pagos y registros para mensajeros**, conectada a la infraestructura pública de pagos y, cuando corresponda, a la CBDC, que permita a las aplicaciones de mensaje ofrecer, dentro de los grupos: (i) **recaudaciones con panel transparente** — todos los miembros ven el total recaudado y el destino, con recibos verificables (capítulo 1); (ii) **sorteos y rifas benéficas con aleatoriedad verificable** (capítulo 8), cuando estén legalmente autorizados; (iii) para **condominios**, un módulo completo: pago de la tasa condominial por el propio mensajero, registro íntegro de actas y documentos, y **votaciones remotas con sigilo cuando se exija y resultado verificable por todos los condóminos**.

**Quién lo implementa y base legal indicativa.** La API y los rieles son del regulador de pagos y del operador de la CBDC; los mensajeros adhieren como canales, sin convertirse en instituciones financieras. Las votaciones condominiales siguen la ley civil y las convenciones de cada condominio (en Brasil, el Código Civil ya admite asambleas virtuales, Ley nº 14.309/2022); los sorteos siguen su legislación propia de autorización.

**Riesgos y salvaguardas.** Un mensajero no es una caja fuerte: los saldos quedan en las instituciones financieras y en la CBDC, nunca "dentro" de la aplicación de mensajes. Los grupos sociales involucran a personas vulnerables (ancianos, comunidades de fe): se exigen límites, confirmaciones claras antes de cada pago y combate diseñado a las estafas que usen la apariencia oficial del canal. Los datos de votación y de donación siguen minimización y sigilo conforme a la finalidad.

**Fases.** Recaudaciones simples con panel público en el grupo; módulo condominial con administradoras asociadas; sorteos solo donde y cuando estén autorizados por ley.

## 17. Drex Forex y capitalización transparente

**El problema.** El cambio de divisas es caro, lento y concentrado: cambiar reales por moneda extranjera — para viajar, importar, invertir o recibir remesas — atraviesa corresponsales, spreads opacos y horarios limitados. En el otro extremo del minorista, los títulos de capitalización y los productos populares de sorteo asociado tienen un historial público de opacidad: reglas confusas, rendimientos decepcionantes y sorteos que el consumidor no puede auditar, con casos públicos de pérdidas y de conflictos entre consumidores e instituciones.

**La propuesta — en dos ejes:**

**Eje A — Monedas extranjeras tokenizadas (Drex Forex).** Sobre la plataforma de la CBDC, emitir representaciones digitales de monedas extranjeras (dólar, euro, yen, franco suizo y otras), **respaldadas por reservas o por activos correspondientes**, negociables en **pools de liquidez regulados** con operación continua y liquidación inmediata, integradas a un **Pix transfronterizo** interoperable con sistemas instantáneos de otros países. El diseño refleja lo que las finanzas descentralizadas demostraron ser posible en automatización y transparencia — pero con emisor soberano, respaldo verificable, supervisión prudencial y reglas de prevención del lavado. Informes públicos y auditables de respaldo son condición de existencia del producto, no un accesorio.

**Eje B — Capitalización transparente.** Migrar títulos de capitalización y productos de sorteo asociado a emisión y sorteo sobre la plataforma pública: reglas en lenguaje claro registradas previamente, rendimientos calculados por fórmula pública y **sorteos con aleatoriedad verificable** (capítulo 8), con todo el historial auditable por cualquier participante. Los modelos cuya rentabilidad y honradez no puedan ser demostradas públicamente no deberían seguir siendo vendidos al minorista.

**Quién lo implementa y base legal indicativa.** El cambio y las reservas son del banco central y de la ley cambiaria (en Brasil, Ley nº 14.286/2021, el nuevo marco cambiario); la emisión de moneda extranjera tokenizada respaldada por reservas de otro país exige, realistamente, acuerdos entre bancos centrales o respaldo en activos de mercado — este documento registra que el diseño institucional es la parte difícil, no la tecnología. Los títulos de capitalización, en Brasil, son regulados por la SUSEP; la migración de riel no cambia el regulador, cambia la auditabilidad.

**Riesgos y salvaguardas.** Una moneda extranjera demasiado fácil en manos del minorista puede acelerar la dolarización informal y la fuga en crisis: límites por usuario, finalidad declarada, supervisión cambiaria plena e implantación comenzando por remesas y comercio exterior de pequeño valor. Los pools de liquidez exigen formadores de mercado regulados y reglas contra la manipulación. En cuanto a la capitalización, la transparencia no transforma un producto malo en bueno: las fórmulas de rendimiento deben ser comparables a alternativas simples (como el ahorro y los títulos públicos), en un simulador público obligatorio.

**Fases.** Estudios con otros bancos centrales y pilotos de remesa; pools institucionales antes del minorista; capitalización transparente primero en productos nuevos, sin migración forzada de stocks.

## 18. Drex para leasing, factoring, alquiler y arrendamiento

**El problema.** Operaciones clásicas de financiamiento y de uso de activos — leasing, arrendamiento operativo y rural, alquiler de bienes y factoring (anticipo de créditos por cobrar) — se mueven con contratos en papel, registros dispersos, verificación manual de titularidad y alto costo operativo, que recae sobre pequeñas y medianas empresas justamente cuando necesitan liquidez.

**La propuesta.** Una **capa de contratos inteligentes y de registro sobre la CBDC** para esas operaciones: (i) contratos estándar ejecutables, en los que pagos recurrentes, vencimientos, penalidades y devolución del bien se ejecutan automáticamente conforme a las cláusulas; (ii) registro íntegro y único de la titularidad de créditos por cobrar, de modo que el mismo crédito no pueda ser cedido dos veces — el fraude clásico del factoring; (iii) liquidación automática entrega-contra-pago en la cesión de créditos, dando liquidez inmediata a quien anticipa; y (iv) integración, vía APIs, a los sistemas de gestión (ERPs) de las empresas y de las instituciones que operan esos mercados, incluso en el agronegocio (arrendamiento rural y de maquinaria).

**Quién lo implementa y base legal indicativa.** El riel y el registro son infraestructura regulada por el banco central (en Brasil, el registro de créditos por cobrar ya está disciplinado y es operado por registradoras autorizadas — la propuesta lo conecta a la liquidación en CBDC); los contratos siguen el derecho privado y las leyes sectoriales (arrendamiento mercantil, Ley nº 6.099/1974; fomento mercantil, en la disciplina aplicable). La CVM participa cuando los créditos sean empaquetados en fondos o valores mobiliarios.

**Riesgos y salvaguardas.** Automatizar una cláusula injusta es injusticia eficiente: los contratos inteligentes minoristas y de pequeñas empresas deben usar modelos homologados, con cláusulas de protección inderogables y canal humano de impugnación. Los errores de programación exigen gobernanza de código (auditoría, versionado, mecanismo de corrección supervisado). La ejecución automática de garantías debe respetar el debido proceso y los límites legales de cobro.

**Fases.** Registro único anti-doble-cesión de créditos por cobrar conectado a la liquidación; contratos estándar de leasing y alquiler con instituciones voluntarias; integración con ERPs y expansión sectorial.

---

## Cierre: hoja de ruta común de implementación

Las dieciocho propuestas comparten el mismo camino responsable:

1. **Estudio público** — análisis de impacto regulatorio, de protección de datos y de estabilidad financiera, publicado para comentarios.
2. **Piloto controlado** — público y alcance delimitados, criterios de éxito definidos *antes* del inicio, resultados publicados al final, incluidos los fracasos.
3. **Expansión gradual** — ampliación por franjas de valor, de público y de territorio, con revisión de límites en cada etapa.
4. **Evaluación independiente** — métricas públicas y continuas: costo por transacción, tiempo de liquidación, tasas de fraude, reclamos por usuario, inclusión (uso por franja de renta, edad y región) y efectos sobre crédito y competencia.
5. **Reversibilidad** — ninguna etapa debe crear una dependencia irreversible antes de probar su valor; los canales anteriores solo se apagan cuando el sustituto sea comprobadamente accesible para todos.

**Gobernanza.** Cada propuesta indica su implementador natural — banco central, regulador de mercado, regulador de seguros, Tesoro, legislador o sector privado regulado — porque atribuir todo a un único órgano es la forma más rápida de que una buena idea muera en el cajón equivocado. Donde la competencia sea compartida, la coordinación debe ser formal y pública.

**Invitación.** Este documento es una contribución al debate público. Puede ser reproducido, traducido, criticado y adaptado, en su totalidad o en parte, por cualquier persona, institución o país, con indicación de esta fuente. Las ideas de infraestructura financiera pertenecen, en última instancia, a las sociedades que las utilizan: que sean, por lo tanto, discutidas a la luz del día, con números, pilotos y evidencias — y adoptadas solo donde demuestren, en la práctica, que hacen la vida financiera de las personas más barata, más segura y más libre.
