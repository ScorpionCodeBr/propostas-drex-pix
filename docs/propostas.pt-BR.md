# Infraestrutura Financeira Programável — Propostas para o Debate Público

> ## Nota inicial — ideias abertas à aplicação e à implementação
>
> As ideias reunidas neste documento foram originalmente enviadas como propostas ao **piloto do Drex**, a plataforma de moeda digital do Banco Central do Brasil, e são agora publicadas para **debate público**.
>
> **Qualquer país, governo, banco central, órgão público ou regulador, instituição ou empresa pode aplicar e implementar estas ideias — no todo ou em parte, no que couber à sua competência e ao seu ordenamento jurídico — adaptando-as à sua própria realidade, sem necessidade de autorização de quem quer que seja.** Elas são oferecidas ao debate e ao uso público: não pertencem a um autor, a um órgão ou a um país, e nenhum capítulo deve ser lido como dirigido exclusivamente ao Brasil, ainda que vários exemplos partam da experiência brasileira do Pix e do Drex.

## Preâmbulo

As ideias reunidas neste documento foram originalmente formuladas e enviadas como propostas ao piloto do Drex, a plataforma de moeda digital do Banco Central do Brasil, no contexto dos debates sobre a modernização do sistema financeiro brasileiro e do sucesso do Pix como infraestrutura pública de pagamentos instantâneos.

Elas são agora publicadas, reunidas, organizadas e aprimoradas, com uma finalidade mais ampla: **servir ao debate público**. Nenhuma delas é dirigida a uma autoridade específica, e nenhuma depende de um único país ou instituição. No que couber, cada proposta pode ser adotada, adaptada ou criticada por **qualquer país, órgão público, banco central, regulador, instituição financeira ou empresa**, respeitados o ordenamento jurídico local e as competências de cada ente.

Este documento não tem autor identificado e não representa posição oficial de nenhuma instituição. É uma contribuição aberta: textos, desenhos de sistema e roteiros de implementação são oferecidos para discussão, teste e aperfeiçoamento coletivo. Onde uma proposta depender de lei, de regulador específico ou de infraestrutura que ainda não existe, isso é dito expressamente — porque uma ideia só contribui para o debate quando seus limites são tão claros quanto suas promessas.

## Princípios comuns

Cinco princípios atravessam todas as propostas:

1. **Verificabilidade.** Todo documento, título, comprovante ou registro financeiro relevante deve poder ser conferido por quem dele depende, sem depender da palavra de quem o emitiu.
2. **Registro confiável e, quando cabível, imutável.** Registros distribuídos (blockchain/DLT) e assinaturas digitais qualificadas devem substituir arquivos facilmente adulteráveis sempre que a integridade do registro for o bem jurídico protegido.
3. **Desintermediação seletiva.** Intermediários devem ser eliminados onde apenas acrescentam custo e atrito, e mantidos onde exercem função real de gestão de risco, crédito ou proteção ao usuário. Desintermediar não é um fim em si: é um meio para reduzir custo sem transferir risco oculto ao elo mais fraco.
4. **Inclusão e proporcionalidade.** Nenhuma inovação pode excluir quem não tem smartphone recente, conectividade estável ou familiaridade digital. Toda solução deve prever canal alternativo, limites proporcionais ao risco e implantação gradual.
5. **Implementação por fases, com pilotos mensuráveis.** Nenhuma proposta deve nascer obrigatória e universal. O caminho correto é: estudo, piloto controlado, avaliação pública de resultados, expansão gradual e, só então, eventual obrigatoriedade.

---

## 1. Comprovantes bancários verificáveis: assinatura digital e QR Code

**O problema.** Comprovantes de transferência e de pagamento circulam hoje, em grande parte, como imagens ou PDFs facilmente editáveis. Casos amplamente noticiados de comprovantes falsificados — usados, por exemplo, para simular doações e pagamentos que nunca ocorreram — mostram a gravidade da falha: quem recebe um comprovante, em geral, não tem meio prático de conferir se a operação existiu. A fraude lesa terceiros de boa-fé, corrói a confiança no sistema de pagamentos e viola o princípio da boa-fé objetiva (art. 422 do Código Civil brasileiro) que deve reger as relações econômicas.

**A proposta.** Todo comprovante de operação financeira emitido por instituição autorizada deve conter: (i) assinatura digital qualificada da instituição emissora, que garanta autenticidade e integridade; e (ii) um código QR (ou identificador equivalente) que permita a qualquer interessado verificar, em canal oficial da instituição ou em serviço de verificação regulado, se aquela operação existe, com valor, data e partes correspondentes — exibindo apenas os dados necessários à conferência, e nada além disso.

**Como funciona.** A verificação não expõe a conta de ninguém: o código carrega um identificador opaco e uma assinatura; o serviço de verificação responde apenas "confere / não confere" para os dados apresentados por quem consulta (valor, data, beneficiário). É o mesmo modelo já usado para verificar a autenticidade de documentos judiciais e de notas fiscais eletrônicas.

**Por que o documento atual não faz prova — e o assinado faz.** O comprovante de hoje é entregue em papel térmico, que apaga com o tempo, ou em PDF sem assinatura, editável por qualquer pessoa: impugnado em juízo, ele se enquadra na regra fraca das reproduções (no Brasil, CPC/2015, art. 422, § 1º: a imagem impugnada exige autenticação eletrônica que o cliente não tem, porque o banco não lhe deu nenhuma). O comprovante assinado inverte a posição: a MP nº 2.200-2/2001, art. 10, § 1º, presume verdadeiras, em relação ao signatário, as declarações de documento eletrônico produzido com certificação ICP-Brasil (regra civil correspondente: Código Civil, art. 219); a Lei nº 14.063/2020, art. 4º, classifica essa assinatura como qualificada, a de maior confiabilidade, e já a exige nas emissões de notas fiscais eletrônicas (art. 5º, § 2º, III); e o CPC, art. 411, II, considera autêntico o documento cuja autoria é identificada por meio legal de certificação, inclusive eletrônico. No plano consumerista, o CDC garante informação adequada e clara (art. 6º, III) e a facilitação da defesa dos direitos do consumidor, com inversão do ônus da prova quando ele for hipossuficiente (art. 6º, VIII) — hipossuficiência que, aqui, é técnica e informacional, pois todos os registros da operação estão do lado do banco; entregar-lhe prova verificável é resolver essa assimetria na origem, e não em litígio.

**Verificação offline e a lição da nota fiscal.** A carga do QR deve ser assinada — dados essenciais, hash e assinatura — de modo que a conferência possa ser feita sem rede e sem consultar o emissor, com a chave pública oficial da instituição; o canal online é um segundo canal (confirma, por exemplo, que não houve estorno), nunca o único caminho de verificação. É o desenho que o Brasil já opera no documento fiscal: a NF-e/NFC-e é um XML assinado com ICP-Brasil e autorizado pela fazenda estadual, com chave de acesso de 44 dígitos impressa até no documento auxiliar em papel (DANFE) e consulta pública aberta a qualquer pessoa. Se a venda de um bem exige comprovante assinado e verificável, o pagamento desse bem não pode exigir menos. O papel, por fim, não exclui ninguém: o QR assinado impresso no próprio papel o torna verificável, e a cópia digital assinada pode ser reimpressa sem perda — a prova está nos bytes assinados, não no suporte que apaga.

**Quem implementa e base legal indicativa.** O banco central, como regulador dos arranjos de pagamento (no Brasil, Lei nº 12.865/2013), pode impor o padrão aos participantes; a validade da assinatura eletrônica qualificada já é reconhecida (no Brasil, MP nº 2.200-2/2001, que institui a ICP-Brasil, e Lei nº 14.063/2020). A Lei de Acesso à Informação e o Código de Defesa do Consumidor reforçam o dever de informação clara e verificável.

**Riscos e salvaguardas.** O principal risco é de privacidade: a verificação deve ser desenhada para não vazar saldo, histórico ou dados desnecessários (minimização, nos termos da LGPD — Lei nº 13.709/2018). Deve haver canal de verificação acessível a quem não tem smartphone (consulta por código alfanumérico em canal telefônico ou presencial).

**Fases.** Piloto voluntário com as maiores instituições; padronização do formato; obrigatoriedade gradual, começando por comprovantes de transferências acima de determinado valor e por operações usadas como prova perante terceiros.

## 2. Fim do papel: títulos de crédito exclusivamente eletrônicos

**O problema.** Cheques físicos, duplicatas em papel e notas promissórias físicas concentram fraudes clássicas: falsificação, emissão sem fundos, roubo de talonários e emissão desenfreada sem registro. Grandes crises empresariais recentes evidenciaram outro lado do mesmo problema: empresas capazes de emitir volumes de títulos e obrigações muito além de sua capacidade real, em ambiente de baixa visibilidade para credores e reguladores. O papel é, ao mesmo tempo, frágil contra fraude e opaco contra abuso.

**A proposta.** Cheques, duplicatas, notas promissórias e demais títulos de crédito passam a existir **exclusivamente em forma eletrônica**, com: (i) emissão e circulação registradas em registradora autorizada ou em registro central supervisionado; (ii) autenticação forte do emitente e mecanismos de validação instantânea (inclusive QR Code); (iii) no caso do cheque eletrônico, garantia de liquidação desenhada de modo a eliminar a emissão sem provisão — por bloqueio prévio de fundos ou por garantia da instituição, conforme o modelo adotado; e (iv) **limites prudenciais de emissão** vinculados à capacidade financeira demonstrável do emitente, análogos aos limites já aplicados ao crédito bancário.

**Quem implementa e base legal indicativa.** O banco central e o legislador, com os reguladores de mercado (no Brasil, CVM para valores mobiliários). O Brasil já deu passos nessa direção: a duplicata escritural foi instituída pela Lei nº 13.775/2018 e regulamentada para registro em entidades autorizadas pelo Banco Central — a proposta generaliza e completa esse caminho, incluindo cheque e nota promissória. A Lei do Cheque (Lei nº 7.357/1985) precisaria de revisão legislativa.

**Riscos e salvaguardas.** Exclusão digital de pequenos emitentes (mitigar com canais assistidos e prazos longos de transição); concentração do registro em poucas registradoras (mitigar com interoperabilidade obrigatória e supervisão); e o risco de que limites de emissão mal calibrados sufoquem o crédito comercial legítimo (mitigar com limites baseados em dados reais de faturamento e revisão periódica).

**Fases.** Consolidação da duplicata escritural; cheque eletrônico opcional e depois exclusivo para pessoas jurídicas; transição final do papel com prazo amplo e campanhas de inclusão.

## 3. Cartão Pix e terminais abertos: pagar sem bandeiras

**O problema.** No modelo tradicional de cartões, cada transação atravessa bandeiras, adquirentes, gateways e processadoras, e cada elo cobra. O custo final recai sobre o comerciante e, embutido nos preços, sobre o consumidor. Comerciantes pagam ainda aluguel ou taxas recorrentes pelas maquininhas. Benefícios como vale-refeição e vale-alimentação sofrem o mesmo problema em grau extremo: taxas altas fazem estabelecimentos recusarem os cartões, e a separação rígida entre "refeição" e "alimentação" impede o trabalhador de usar o saldo onde realmente precisa.

**A proposta.** Criar um **instrumento de pagamento nativo do Pix** — um cartão (e equivalentes) que movimenta diretamente a conta do usuário pela infraestrutura pública de pagamentos instantâneos, sem bandeira nem adquirente tradicionais. Dele decorrem quatro medidas:

1. **Formas físicas variadas:** além do cartão, dispositivos vestíveis e objetos com NFC — anéis, pulseiras, pingentes — vinculados à conta, para pagar por aproximação sem celular.
2. **Terminais abertos:** especificação pública e aberta (open source) de terminal de recebimento via Pix, para qualquer fabricante produzir maquininhas vendidas uma única vez, **sem taxa por transação** cobrada por intermediário do arranjo.
3. **Benefícios flexíveis:** saldos de vale-refeição e vale-alimentação recebidos nesse instrumento poderiam ser usados em qualquer estabelecimento de alimentação — restaurante ou supermercado — eliminando a segmentação artificial que hoje prejudica o trabalhador.
4. **Liquidação instantânea ao comerciante**, pelo valor integral, como já ocorre no Pix.

**Quem implementa e base legal indicativa.** O banco central detém e regula o arranjo Pix (no Brasil, Regulamento do Pix, anexo à Resolução BCB nº 1/2020) e pode criar o instrumento e a especificação aberta de terminais. A flexibilização dos vales depende de lei e do regulador do programa de alimentação do trabalhador (no Brasil, Lei nº 14.442/2022 e normas do PAT), não do banco central isoladamente — este documento registra essa fronteira de competência para que o debate seja honesto.

**Riscos e salvaguardas.** Um arranjo público dominante exige governança transparente de custos: a infraestrutura tem custo real, que deve ser explicitado e financiado de forma clara, e não simplesmente transferido. Terminais abertos exigem certificação de segurança rigorosa para não virarem vetor de fraude. A aceitação deve começar voluntária e por incentivos, não por coerção.

**Fases.** Especificação aberta e certificação de terminais; piloto do instrumento com instituições voluntárias; integração gradual dos benefícios, condicionada à alteração legal cabível.

## 4. Um só instrumento para todas as contas: agregação e bloqueio unificado

**O problema.** Quem tem contas em vários bancos carrega vários cartões, vários aplicativos e, em caso de roubo, precisa bloquear cada instrumento separadamente, banco a banco, enquanto o prejuízo corre.

**A proposta.** Sobre a infraestrutura de **Open Finance** (compartilhamento consentido de dados e iniciação de pagamentos), criar: (i) um **painel unificado** — público ou privado, desde que regulado — em que o usuário vê saldos e movimenta todas as suas contas; (ii) a possibilidade de um **único instrumento de pagamento** (o cartão do capítulo anterior, ou qualquer cartão) rotear cada compra para a conta escolhida, ou distribuí-la entre contas conforme regra definida pelo usuário; e (iii) um **bloqueio unificado**: um único comando — no painel, por telefone ou em qualquer instituição participante — bloqueia imediatamente todos os cartões e credenciais de pagamento do usuário em todas as instituições.

**Quem implementa e base legal indicativa.** O regulador do Open Finance (no Brasil, Resolução Conjunta nº 1/2020 e normas do Banco Central) e as instituições participantes; o roteamento de pagamentos usa a iniciação de transação de pagamento já prevista no Pix.

**Riscos e salvaguardas.** A agregação concentra risco: o painel vira alvo valioso. Exigem-se autenticação forte, consentimento granular e revogável, responsabilidade clara por transações não reconhecidas e a regra de que nenhum agregador possa reter credenciais bancárias do usuário. O bloqueio unificado, por sua vez, deve ter desbloqueio igualmente seguro, para não virar ferramenta de perseguição ou de golpe.

**Fases.** Bloqueio unificado primeiro (medida de segurança pura, de baixo risco sistêmico); painel de consulta em seguida; roteamento multi-contas por último, após testes de responsabilidade e de experiência do usuário.

## 5. Comanda digital: consumo individual, transparente e sem filas

**O problema.** Bares, restaurantes, boates e casas de show que operam com comandas físicas geram um repertório conhecido de conflitos: anotações erradas, perda da comanda com cobrança de multa, comandas coletivas impostas a mesas e filas longas de saída para conferência e pagamento.

**A proposta.** Uma funcionalidade padronizada nos aplicativos das instituições financeiras — ou em carteiras interoperáveis — pela qual o cliente, ao entrar no estabelecimento, faz uma **assinatura digital de ingresso**: um registro eletrônico que o vincula, individualmente, ao consumo que fizer. Cada item consumido aparece em tempo real no aplicativo do cliente, com preço. Ao final, o cliente paga pelo próprio aplicativo e recebe um **QR Code de liberação** para sair sem fila. A assinatura de ingresso funciona como reconhecimento eletrônico da obrigação de pagar pelo que consumir, dando segurança jurídica ao estabelecimento contra calotes, e ao cliente, contra cobranças indevidas.

**Quem implementa e base legal indicativa.** Trata-se sobretudo de padrão de mercado sob supervisão do regulador de pagamentos; a validade de declarações de vontade e contratos eletrônicos decorre do Código Civil e da legislação de assinaturas eletrônicas. A proteção do consumidor (vedação de multas abusivas por perda de comanda, já reconhecida na jurisprudência consumerista brasileira) é reforçada, e não substituída, pela solução digital.

**Riscos e salvaguardas.** Ninguém pode ser obrigado a ter smartphone para frequentar um estabelecimento: o meio físico deve continuar disponível como alternativa. O registro de presença gera dado sensível de localização e hábito — deve ser minimizado, com prazo curto de retenção e vedação de uso para marketing sem consentimento.

**Fases.** Padrão aberto de integração estabelecimento–carteiras; adoção voluntária por casas de show e boates (onde a dor é maior); expansão conforme aceitação.

## 6. Pagamentos por biometria: palma da mão e face

**O problema e a oportunidade.** Pagar sem carteira, sem cartão e sem celular é tecnicamente possível: pagamentos por biometria da palma e por reconhecimento facial já operam em escala em países da Ásia, inclusive em máquinas de venda automática e no transporte público. A biometria pode também agilizar acesso a eventos e ao transporte, eliminando filas de conferência de ingressos e documentos.

**A proposta.** Criar, sob regulação, uma **credencial biométrica de pagamento opt-in**: o usuário cadastra, uma única vez e com consentimento expresso, um modelo biométrico (palma ou face) vinculado às suas contas; nos estabelecimentos e serviços aderentes, paga ou se identifica pela biometria, com confirmação proporcional ao valor. As bases biométricas já existentes no Estado (identificação civil e eleitoral) **não** devem ser simplesmente abertas por API a operadores privados: o desenho correto é o de verificação federada, em que o operador recebe apenas "confere / não confere", sem acesso à base.

**Quem implementa e base legal indicativa.** O regulador de pagamentos para o arranjo; o tratamento de dado biométrico é tratamento de dado pessoal sensível e exige base legal estrita, consentimento específico e relatório de impacto (no Brasil, LGPD, arts. 5º, II, e 11).

**Riscos e salvaguardas — este é o capítulo em que a cautela manda.** Biometria é irrevogável: uma senha vaza e se troca; um rosto, não. Por isso: adesão **sempre voluntária**, com alternativa não biométrica garantida e equivalente; armazenamento preferencialmente em modelo descentralizado ou com modelos matemáticos (templates) protegidos e segregados por finalidade; proibição de uso secundário (vigilância, marketing, identificação em massa); limites de valor por transação biométrica; e auditoria independente. Sem essas condições, a proposta não deve avançar — conveniência não compensa a criação de uma infraestrutura de identificação universal reutilizável para fins estranhos ao pagamento.

**Fases.** Pilotos fechados (transporte público de uma cidade, eventos), avaliação de impacto publicada, expansão condicionada a resultados e a parecer das autoridades de proteção de dados.

## 7. Câmara de Compensação Multilateral de Dívidas

**O problema.** Dívidas formam cadeias e ciclos invisíveis: A deve a B, B deve a C, C deve a A. Cada um espera receber para pagar, a liquidez fica travada e a inadimplência se propaga — embora, em termos líquidos, parte dessas obrigações pudesse simplesmente se cancelar. O mesmo ocorre entre empresas e o setor público, inclusive com créditos judiciais contra o Estado (no Brasil, precatórios) que demoram anos para virar caixa, enquanto o mesmo credor deve tributos ou financiamentos.

**A proposta.** Uma **Câmara de Compensação Multilateral de Dívidas**: ambiente regulado em que pessoas, empresas e instituições registram créditos e débitos exigíveis e consentem em participar de rodadas de compensação. Algoritmos identificam ciclos e cadeias e propõem a **compensação proporcional ao valor de face**, extinguindo obrigações pelo menor valor comum e liberando apenas o saldo líquido. Créditos contra o setor público, inclusive precatórios, poderiam entrar como ativo compensável contra débitos do mesmo titular perante o setor público, dentro dos limites constitucionais e legais de cada crédito.

**Quem implementa e base legal indicativa.** A compensação é instituto clássico do direito privado (no Brasil, Código Civil, arts. 368 a 380), mas a compensação multilateral organizada exige lei ou regulamento que discipline adesão, exigibilidade dos créditos admitidos, sigilo e efeitos perante terceiros; a operação caberia a infraestrutura de mercado autorizada e supervisionada pelo banco central e, conforme os ativos, pela CVM. Com precatórios, respeitam-se a ordem cronológica e as regras constitucionais próprias (no Brasil, art. 100 da Constituição) — a câmara não pode virar atalho que fure a fila constitucional.

**Riscos e salvaguardas.** Créditos podres ou litigiosos não podem contaminar a câmara: só entram créditos líquidos, certos e admitidos por ambas as partes ou homologados. Há risco de a compensação forçada disfarçada prejudicar credores que não aderiram — por isso a adesão é voluntária e a compensação só vincula participantes quanto aos créditos que eles próprios inscreveram.

**Fases.** Piloto B2B em cadeias produtivas delimitadas; módulo de compensação com o setor público; abertura gradual a pessoas físicas com créditos padronizados.

## 8. Drex para cultura, filantropia e sorteios auditáveis

**O problema.** Projetos culturais têm dificuldade crônica de captar recursos; campanhas filantrópicas sofrem com desconfiança sobre destino das doações; rifas e sorteios beneficentes operam com pouca ou nenhuma verificabilidade, o que convida a desvios e fraudes.

**A proposta.** Usar uma moeda digital de banco central (CBDC) — no Brasil, o Drex — e contratos inteligentes como trilho comum para três aplicações:

1. **Captação cultural:** projetos (filmes, espetáculos, óperas, shows) emitem cotas digitais registradas, adquiríveis diretamente pelo público investidor, com direito a retorno proporcional e auditável ao desempenho do projeto. O registro público do total captado e das distribuições elimina a caixa-preta entre produtor e investidor.
2. **Filantropia rastreável:** doações registradas de ponta a ponta, com total arrecadado e destinação visíveis a doadores e fiscalizadores, em painéis públicos de prestação de contas.
3. **Sorteios com aleatoriedade verificável:** o sorteio beneficente passa a ser executado por mecanismo de aleatoriedade pública e auditável — por exemplo, derivado de fontes públicas imprevisíveis combinadas em protocolo aberto (blockchain pública, código aberto), de modo que qualquer pessoa possa conferir, matematicamente, que o resultado não foi manipulado.

**Quem implementa e base legal indicativa.** A plataforma de CBDC é do banco central; a oferta de cotas com promessa de retorno é, em regra, valor mobiliário e depende do regulador de mercado (no Brasil, CVM, Lei nº 6.385/1976) — inclusive em seus regimes simplificados de crowdfunding de investimento. Sorteios e distribuição de prêmios dependem de autorização legal específica (no Brasil, Lei nº 5.768/1971 e normas aplicáveis às entidades beneficentes). Este documento não propõe contornar nenhum desses regimes: propõe dar a eles um trilho mais transparente.

**Riscos e salvaguardas.** Cota cultural não é aplicação segura: é investimento de risco, e deve ser vendido como tal, com limites por investidor não qualificado e advertências claras. Rastreabilidade de doações deve preservar o anonimato do doador que o desejar (publicidade dos fluxos do recebedor, não da identidade de quem doa).

**Fases.** Piloto filantrópico com entidades auditadas; sorteios beneficentes autorizados em ambiente controlado; cotas culturais dentro do regime regulado de crowdfunding já existente.

## 9. Tokenização e captação direta: empresas, ações e fundos imobiliários

**O problema.** Captar recursos no mercado de capitais é caro e intermediado: bancos, corretoras, depositárias e a própria infraestrutura de bolsa cobram em cada etapa, o que exclui empresas menores e reduz o retorno do investidor. A negociação tem horário, a liquidação tem prazo e a distribuição de rendimentos é um processo burocrático.

**A proposta.** Sobre a plataforma de CBDC e registros distribuídos regulados, permitir:

1. **Emissão tokenizada de participações:** empresas emitem cotas ou ações em forma de tokens registrados, com a propriedade de cada investidor lançada em sua carteira e os rendimentos (dividendos e juros) distribuídos automaticamente por contrato inteligente, na proporção exata da participação.
2. **Negociação estendida e liquidação imediata:** mercados regulados de ativos tokenizados podem operar em janelas mais amplas, com liquidação entrega-contra-pagamento atômica (o ativo e o pagamento trocam de mãos no mesmo instante, eliminando risco de liquidação).
3. **Fundos imobiliários digitais:** fundos de investimento imobiliário com cotas digitais registradas em DLT, dividendos pagos automaticamente nas contas dos cotistas e governança digital transparente — captação, alocação e desempenho visíveis em tempo real aos cotistas.

**Quem implementa e base legal indicativa.** Este é, por excelência, território do **regulador de valores mobiliários** (no Brasil, a CVM), com o banco central fornecendo o trilho de liquidação em CBDC. A proposta **não** é eliminar a bolsa e as corretoras por decreto: é permitir que a emissão e a negociação tokenizadas concorram com o modelo atual sob as mesmas regras de proteção ao investidor — quem desempenhar função de infraestrutura crítica continua regulado, seja qual for a tecnologia. Experiências de sandbox regulatório de tokenização já existem e devem ser o caminho.

**Riscos e salvaguardas.** Tokenizar não saneia ativo ruim: um título podre em blockchain continua podre. Mantêm-se íntegros registro, auditoria, deveres de informação e responsabilidade de administradores. Liquidez de mercado secundário não nasce da tecnologia — exige formadores de mercado e demanda real; promessas de "liquidez instantânea" devem ser tratadas como publicidade enganosa quando não houver mercado efetivo.

**Fases.** Expansão dos sandboxes de tokenização; fundos imobiliários tokenizados com administradores já regulados; negociação estendida apenas para classes de ativos com profundidade comprovada.

## 10. Registro de seguros em plataforma digital pública

**O problema.** Apólices de seguro — sobretudo de vida — são documentos que o beneficiário muitas vezes nem sabe que existem. Quando o segurado morre, famílias deixam de receber indenizações por desconhecimento, por burocracia ou por dificuldade de localizar a apólice, enquanto o processo de aviso e pagamento se arrasta por canais manuais.

**A proposta.** Registrar as apólices em registro digital imutável e consultável (na plataforma de CBDC ou em registro interoperável supervisionado), de modo que: (i) cada apólice tenha existência verificável e íntegra; (ii) no seguro de vida, registrado o óbito em base oficial, o sistema **notifique automaticamente os beneficiários** por seus aplicativos bancários ou canais oficiais; e (iii) aprovada a regulação do sinistro, o pagamento seja feito instantaneamente pela infraestrutura de pagamentos (Pix).

**Quem implementa e base legal indicativa.** Seguros são regulados pelo órgão setorial próprio (no Brasil, SUSEP e CNSP, sob o Decreto-Lei nº 73/1966), não pelo banco central. Ao banco central caberia apenas o trilho de pagamento e, se for o caso, a plataforma de registro. A notificação automática depende de integração com o registro civil de óbitos, com base legal e proteção de dados.

**Riscos e salvaguardas.** A notificação não pode preceder a confirmação formal do óbito nem expor dados a quem não é beneficiário. Registro imutável deve conviver com o direito de retificação de dados pessoais: registra-se a prova criptográfica (hash) e o estado atual, não dados pessoais gravados de forma irreversível em cadeia pública. A automação não elimina a análise de sinistro nem as hipóteses legais de negativa de cobertura — elimina apenas o desconhecimento e a demora injustificada.

**Fases.** Registro consultável pelo próprio segurado; consulta por beneficiários; integração com registro de óbitos em piloto com seguradoras voluntárias.

## 11. Conta direta no banco central e conta soberana de reserva

**O problema.** Todo o dinheiro eletrônico do cidadão está, hoje, como depósito em bancos comerciais: é um crédito contra um banco, sujeito — ainda que com garantias como fundos garantidores de depósitos, até certos limites — ao risco da instituição. Em crises, a corrida aos bancos é racional do ponto de vista individual e devastadora do ponto de vista coletivo. Ao mesmo tempo, o acesso a títulos públicos pelo varejo passa por intermediários e taxas de custódia que a tecnologia atual já permitiria reduzir.

**A proposta — em duas camadas que não se confundem:**

**Camada 1 — Conta de reserva em CBDC.** Permitir que pessoas e empresas mantenham saldo diretamente no banco central, em moeda digital oficial (Drex), como **reserva de valor**: esse saldo não é emprestado, não é alavancado e não rende crédito a terceiros — é dinheiro do banco central em forma digital, com a mesma natureza do papel-moeda, só que eletrônico. Movimentação e conversão instantâneas pela infraestrutura pública de pagamentos.

**Camada 2 — Conta Soberana integrada ao Tesouro ("Pix Tesouro").** Integrar a conta de varejo ao ecossistema de identidade digital pública e à plataforma de títulos públicos, formando uma carteira soberana: saldo em CBDC e títulos públicos (inclusive título de varejo atrelado à taxa básica, de baixo valor mínimo e resgate quase contínuo) no mesmo ambiente, **sem taxa de custódia de terceiros para pessoas físicas**, com registro primário em livro-razão sob gestão pública. A carteira oferece meios de pagamento próprios — cartão com NFC, vestíveis e, nas condições estritas do capítulo 6, biometria — e o arranjo soberano deve ser aceito nos terminais de pagamento do país, em condições reguladas.

**Quem implementa e base legal indicativa.** CBDC de varejo direta exige, na maioria dos países, **lei** que defina natureza, limites e remuneração (em geral, nenhuma), além de desenho do banco central; a integração com títulos públicos é ato conjunto com o Tesouro Nacional e o legislador orçamentário. Não é medida que um regulador tome sozinho — e este documento a apresenta como proposta de política pública, não como sugestão administrativa.

**Riscos e salvaguardas — o capítulo exige franqueza.** Uma conta direta sem limites pode, em crise, acelerar corridas bancárias digitais e esvaziar o crédito bancário em tempos normais, encarecendo o crédito para todos. Por isso o desenho internacional prudente inclui: **limites de saldo por pessoa** calibrados para função de reserva e pagamento — não de investimento ilimitado; ausência de remuneração ou remuneração desestimulante acima de certa faixa; conversão ordenada e comunicação clara em cenários de estresse; e preservação do papel dos bancos no crédito, que a conta soberana não substitui. Com esses limites, a conta funciona como válvula de segurança do cidadão sem desmontar o sistema de crédito; sem eles, torna-se ela mesma um risco sistêmico. Este documento defende a versão com limites.

**Fases.** Estudos públicos de impacto sobre crédito e estabilidade; piloto com limites baixos e público delimitado; expansão gradual condicionada a evidências, com revisão periódica dos limites.

## 12. Registro de depósitos em espécie e de cupons fiscais

**O problema.** Dinheiro em espécie é o elo menos rastreável do sistema: depósitos em espécie de origem duvidosa, contabilidade paralela e vendas sem registro fiscal sustentam lavagem de dinheiro e fraude contábil, e dificultam até a verificação de obrigações prudenciais das próprias instituições.

**A proposta.** (i) Depósitos em espécie acima de limites proporcionais ao risco passam a gerar **registro digital imutável e comprovante verificável**, alimentando a supervisão e a contabilidade das instituições com dados íntegros; (ii) operações comerciais geram **cupom fiscal eletrônico registrado** em infraestrutura íntegra e auditável (DLT permissionada sob governança pública), vinculado à transação, de modo que a omissão ou a adulteração de vendas deixe rastro detectável.

**Quem implementa e base legal indicativa.** A prevenção à lavagem é regida por lei específica e pela unidade de inteligência financeira (no Brasil, Lei nº 9.613/1998 e COAF); documentos fiscais eletrônicos são competência das administrações tributárias — no Brasil, a nota fiscal eletrônica já é realidade consolidada, e a proposta estende sua lógica de integridade, não cria um imposto nem um cadastro novo de cidadãos.

**Riscos e salvaguardas.** Rastreabilidade financeira é poder, e poder exige freio: os registros servem à supervisão e à persecução de ilícitos **mediante os acessos e autorizações que a lei já prevê** — não à vigilância generalizada de compras lícitas. Registram-se provas de integridade e dados exigidos por lei, com minimização, sigilo fiscal preservado e trilhas de auditoria sobre quem acessa o quê. Limites de valor e proporcionalidade evitam onerar o pequeno comércio e a economia informal em transição para a formalidade.

**Fases.** Aperfeiçoamento dos registros de espécie já existentes; interoperabilidade entre fiscos e supervisão financeira; piloto de cupom em DLT apenas onde agregar integridade comprovável ao que já existe.

## 13. Infoprodutos e financiamento coletivo sem plataforma

**O problema.** Criadores de produtos digitais — cursos, e-books, assinaturas, streaming independente — e campanhas de financiamento coletivo pagam comissões relevantes a plataformas que, em essência, processam pagamento e exibem uma barra de progresso. O custo é repassado ao consumidor e reduz a margem de quem produz, sobretudo dos independentes.

**A proposta.** Um **protocolo aberto de venda e de arrecadação com contratos inteligentes** sobre a CBDC: (i) para infoprodutos, o pagamento libera automaticamente o acesso ao conteúdo e repassa o valor ao criador, sem intermediário de pagamento além da infraestrutura pública; (ii) para financiamento coletivo, um contrato-padrão público registra contribuições, exibe em tempo real o total e o percentual da meta, e executa regras objetivas — por exemplo, devolução automática se a meta mínima não for atingida no prazo. Tudo com registros íntegros e auditáveis por qualquer participante.

**Quem implementa e base legal indicativa.** O trilho é do banco central; a oferta pública de valores com promessa de retorno continua sob o regulador de mercado quando caracterizar valor mobiliário; doações e pré-vendas seguem o direito do consumidor e as normas de cada setor. O protocolo é aberto: plataformas privadas podem continuar existindo e oferecendo curadoria, descoberta e suporte — apenas deixam de ser pedágio obrigatório do pagamento.

**Riscos e salvaguardas.** Sem plataforma, some também a proteção que algumas oferecem (mediação de disputas, curadoria contra golpes). O protocolo deve prever, por desenho: identidade verificada de quem arrecada, regras claras de reembolso exibidas antes da contribuição, e distinção visível entre doação, pré-venda e investimento. Código de contrato-padrão deve ser aberto e auditado.

**Fases.** Contrato-padrão de arrecadação com devolução automática; piloto com criadores e campanhas beneficentes; biblioteca pública de contratos auditados.

## 14. Consórcios com contratos inteligentes

**O problema.** O consórcio — autofinanciamento coletivo para aquisição de bens, muito difundido no Brasil — depende de administradoras que cobram taxas de administração relevantes, com sorteios e assembleias cuja lisura o consorciado não consegue verificar por conta própria, e regras cuja execução é opaca.

**A proposta.** Plataforma de consórcios sobre CBDC e contratos inteligentes: grupos podem ser constituídos com regras públicas e imutáveis (valor da cota, prazo, critérios de sorteio e de lance), contribuições e contemplações registradas de forma transparente, e **sorteios executados com a aleatoriedade verificável** descrita no capítulo 8. A automação reduz custo operacional e, portanto, a taxa de administração; a abertura para constituição de grupos por diferentes administradores — e, em desenho mais avançado, por comunidades com garantia contratada — amplia a concorrência.

**Quem implementa e base legal indicativa.** No Brasil, consórcios são regulados pelo Banco Central (Lei nº 11.795/2008): é um dos casos em que a competência é diretamente do regulador do sistema financeiro. A garantia contra inadimplência do grupo continua exigindo fundo de reserva e, conforme o desenho, garantias reais — contrato inteligente executa regra; não cria solvência.

**Riscos e salvaguardas.** Descentralizar a criação de grupos sem afrouxar a supervisão é o ponto crítico: administradoras continuam autorizadas e responsáveis, grupos seguem com fundo de reserva obrigatório e o contrato inteligente deve ser homologado. A inadimplência de participantes continua existindo — o que muda é a transparência da gestão e a verificabilidade dos sorteios.

**Fases.** Piloto com administradora autorizada e grupo delimitado; homologação de contratos-padrão; abertura gradual.

## 15. Autenticidade de produtos: registro de origem contra a falsificação

**O problema.** Bebidas premium adulteradas, artigos de luxo falsificados, peças e produtos regulados sem procedência: a falsificação lesa consumidores (inclusive com risco à saúde), destrói marcas e alimenta economia criminosa. Hoje, o consumidor não tem como verificar a origem do que compra.

**A proposta.** Um **registro de autenticidade ancorado em infraestrutura pública de registro distribuído** (a plataforma da CBDC ou registro interoperável): o fabricante atribui a cada unidade ou lote um identificador único cuja prova criptográfica (hash) é registrada no momento da produção. O produto carrega um QR Code; ao escaneá-lo, o consumidor verifica, em aplicativo oficial ou aberto, origem, lote, data e cadeia de distribuição registrada — e, na revenda de bens de valor, o histórico de transferências. Informações de sustentabilidade e de cadeia produtiva (origem de insumos, certificações) podem acompanhar o registro, permitindo escolha de consumo informada.

**Quem implementa e base legal indicativa.** Iniciativa típica de cooperação: indústria e varejo registram; o Estado fornece ou certifica a infraestrutura de registro e o arcabouço de defesa do consumidor e de propriedade industrial (no Brasil, Lei nº 9.279/1996 e Código de Defesa do Consumidor). Não exige lei nova para começar: exige padrão comum e governança.

**Riscos e salvaguardas.** O registro prova que *aquele identificador* foi registrado pelo fabricante — não impede, sozinho, que um falsificador copie um QR válido para um produto falso. Mitigações: identificadores de uso verificável (o sistema detecta escaneamentos duplicados em locais incompatíveis), elementos físicos de segurança combinados e canais de denúncia integrados. O registro também não pode virar barreira anticompetitiva contra pequenos produtores: custos de registro devem ser proporcionais e o padrão, aberto.

**Fases.** Pilotos em categorias de alto risco (bebidas premium, medicamentos de alto custo onde a regulação setorial permitir, autopeças); padrão aberto de verificação; expansão por adesão setorial.

## 16. Pagamentos dentro dos mensageiros: grupos, comunidades e condomínios

**O problema.** A vida financeira coletiva do brasileiro acontece dentro de aplicativos de mensagem: grupos de igrejas e comunidades arrecadam para obras e ações sociais; vizinhos organizam vaquinhas; condomínios cobram taxas, votam e prestam contas — quase sempre com controles improvisados, planilhas e comprovantes soltos, sem transparência para os participantes.

**A proposta.** Uma **API pública e regulada de pagamentos e registros para mensageiros**, conectada à infraestrutura pública de pagamentos e, quando cabível, à CBDC, que permita aos aplicativos de mensagem oferecer, dentro dos grupos: (i) **arrecadações com painel transparente** — todos os membros veem total arrecadado e destinação, com recibos verificáveis (capítulo 1); (ii) **sorteios e rifas beneficentes com aleatoriedade verificável** (capítulo 8), quando legalmente autorizados; (iii) para **condomínios**, um módulo completo: pagamento da taxa condominial pelo próprio mensageiro, registro íntegro de atas e documentos, e **votações remotas com sigilo quando exigido e resultado verificável por todos os condôminos**.

**Quem implementa e base legal indicativa.** A API e os trilhos são do regulador de pagamentos e do operador da CBDC; os mensageiros aderem como canais, sem virar instituições financeiras. Votações condominiais seguem a lei civil e as convenções de cada condomínio (no Brasil, o Código Civil já admite assembleias virtuais, Lei nº 14.309/2022); sorteios seguem sua legislação própria de autorização.

**Riscos e salvaguardas.** Mensageiro não é cofre: saldos ficam nas instituições financeiras e na CBDC, nunca "dentro" do aplicativo de mensagens. Grupos sociais envolvem pessoas vulneráveis (idosos, comunidades de fé): exigem-se limites, confirmações claras antes de cada pagamento e combate desenhado a golpes que usem a aparência oficial do canal. Dados de votação e de doação seguem minimização e sigilo conforme a finalidade.

**Fases.** Arrecadações simples com painel público no grupo; módulo condominial com administradoras parceiras; sorteios apenas onde e quando autorizados em lei.

## 17. Drex Forex e capitalização transparente

**O problema.** Câmbio é caro, lento e concentrado: trocar reais por moeda estrangeira — para viajar, importar, investir ou receber remessas — atravessa correspondentes, spreads opacos e horários limitados. No outro extremo do varejo, títulos de capitalização e produtos populares de sorteio associado têm histórico público de opacidade: regras confusas, rendimentos decepcionantes e sorteios que o consumidor não pode auditar, com casos públicos de perdas e de conflitos entre consumidores e instituições.

**A proposta — em dois eixos:**

**Eixo A — Moedas estrangeiras tokenizadas (Drex Forex).** Sobre a plataforma da CBDC, emitir representações digitais de moedas estrangeiras (dólar, euro, iene, franco suíço e outras), **lastreadas em reservas ou em ativos correspondentes**, negociáveis em **pools de liquidez regulados** com operação contínua e liquidação imediata, integradas a um **Pix transfronteiriço** interoperável com sistemas instantâneos de outros países. O desenho espelha o que as finanças descentralizadas demonstraram ser possível em automação e transparência — mas com emissor soberano, lastro verificável, supervisão prudencial e regras de prevenção à lavagem. Relatórios públicos e auditáveis de lastro são condição de existência do produto, não acessório.

**Eixo B — Capitalização transparente.** Migrar títulos de capitalização e produtos de sorteio associado para emissão e sorteio sobre a plataforma pública: regras em linguagem clara registradas previamente, rendimentos calculados por fórmula pública e **sorteios com aleatoriedade verificável** (capítulo 8), com todo o histórico auditável por qualquer participante. Modelos cuja rentabilidade e lisura não possam ser demonstradas publicamente não deveriam continuar a ser vendidos ao varejo.

**Quem implementa e base legal indicativa.** Câmbio e reservas são do banco central e da lei cambial (no Brasil, Lei nº 14.286/2021, o novo marco cambial); a emissão de moeda estrangeira tokenizada lastreada em reservas de outro país exige, realisticamente, acordos entre bancos centrais ou lastro em ativos de mercado — este documento registra que o desenho institucional é a parte difícil, não a tecnologia. Títulos de capitalização, no Brasil, são regulados pela SUSEP; a migração de trilho não muda o regulador, muda a auditabilidade.

**Riscos e salvaguardas.** Moeda estrangeira fácil demais na mão do varejo pode acelerar dolarização informal e fuga em crises: limites por usuário, finalidade declarada, supervisão cambial plena e implantação começando por remessas e comércio exterior de pequeno valor. Pools de liquidez exigem formadores de mercado regulados e regras contra manipulação. Quanto à capitalização, transparência não transforma produto ruim em bom: fórmulas de rendimento devem ser comparáveis a alternativas simples (como a poupança e títulos públicos), em simulador público obrigatório.

**Fases.** Estudos com outros bancos centrais e pilotos de remessa; pools institucionais antes do varejo; capitalização transparente primeiro em novos produtos, sem migração forçada de estoques.

## 18. Drex para leasing, factoring, locação e arrendamento

**O problema.** Operações clássicas de financiamento e de uso de ativos — leasing, arrendamento operacional e rural, locação de bens e factoring (antecipação de recebíveis) — movem-se com contratos em papel, registros dispersos, verificação manual de titularidade e alto custo operacional, que recai sobre pequenas e médias empresas justamente quando precisam de liquidez.

**A proposta.** Uma **camada de contratos inteligentes e de registro sobre a CBDC** para essas operações: (i) contratos-padrão executáveis, em que pagamentos recorrentes, vencimentos, penalidades e devolução do bem são executados automaticamente conforme as cláusulas; (ii) registro íntegro e único da titularidade de recebíveis, de modo que o mesmo recebível não possa ser cedido duas vezes — a fraude clássica do factoring; (iii) liquidação automática entrega-contra-pagamento na cessão de créditos, dando liquidez imediata a quem antecipa; e (iv) integração, via APIs, aos sistemas de gestão (ERPs) das empresas e das instituições que operam esses mercados, inclusive no agronegócio (arrendamento rural e de maquinário).

**Quem implementa e base legal indicativa.** O trilho e o registro são infraestrutura regulada pelo banco central (no Brasil, o registro de recebíveis já é disciplinado e operado por registradoras autorizadas — a proposta o conecta à liquidação em CBDC); os contratos seguem o direito privado e as leis setoriais (arrendamento mercantil, Lei nº 6.099/1974; fomento mercantil, na disciplina aplicável). A CVM participa quando os recebíveis forem empacotados em fundos ou valores mobiliários.

**Riscos e salvaguardas.** Automatizar cláusula injusta é injustiça eficiente: contratos inteligentes de varejo e de pequenas empresas devem usar modelos homologados, com cláusulas de proteção inderrogáveis e canal humano de contestação. Erros de programação exigem governança de código (auditoria, versionamento, mecanismo de correção supervisionado). A execução automática de garantias deve respeitar devido processo e limites legais de cobrança.

**Fases.** Registro único anti-dupla-cessão de recebíveis conectado à liquidação; contratos-padrão de leasing e locação com instituições voluntárias; integração com ERPs e expansão setorial.

---

## Fechamento: roteiro comum de implementação

As dezoito propostas compartilham o mesmo caminho responsável:

1. **Estudo público** — análise de impacto regulatório, de proteção de dados e de estabilidade financeira, publicada para comentários.
2. **Piloto controlado** — público e escopo delimitados, critérios de sucesso definidos *antes* do início, resultados publicados ao final, inclusive os fracassos.
3. **Expansão gradual** — ampliação por faixas de valor, de público e de território, com revisão de limites a cada etapa.
4. **Avaliação independente** — métricas públicas e contínuas: custo por transação, tempo de liquidação, taxas de fraude, reclamações por usuário, inclusão (uso por faixa de renda, idade e região) e efeitos sobre crédito e concorrência.
5. **Reversibilidade** — nenhuma etapa deve criar dependência irreversível antes de provar seu valor; canais anteriores só são desligados quando o substituto for comprovadamente acessível a todos.

**Governança.** Cada proposta indica seu implementador natural — banco central, regulador de mercado, regulador de seguros, Tesouro, legislador ou setor privado regulado — porque atribuir tudo a um único órgão é a forma mais rápida de uma boa ideia morrer na gaveta errada. Onde a competência for compartilhada, a coordenação deve ser formal e pública.

**Convite.** Este documento é uma contribuição ao debate público. Pode ser reproduzido, traduzido, criticado e adaptado, no todo ou em parte, por qualquer pessoa, instituição ou país, com indicação desta fonte. Ideias de infraestrutura financeira pertencem, em última instância, às sociedades que as utilizam: que sejam, portanto, discutidas à luz do dia, com números, pilotos e evidências — e adotadas somente onde demonstrarem, na prática, que tornam a vida financeira das pessoas mais barata, mais segura e mais livre.
