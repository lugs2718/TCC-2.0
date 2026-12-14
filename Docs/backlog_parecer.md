# Backlog de Ajustes — Parecer da Banca

**Projeto:** *Análise de um tubo cilíndrico multicamadas por meio da homogeneização assintótica numérica e método dos elementos finitos*
**Autor:** Luiz Gustavo da Silva Pereira
**Fonte:** `Parecer_TCC_Luiz_Gustavo.docx` — 09/12/2026, 29 comentários (seção 3 do parecer)
**Base auditada:** PDF de 103 p. entregue à banca; fontes LaTeX atuais já em 104 p.
**Criado em:** 10/12/2026
**Natureza:** documento de gestão — não altera o TCC.

---

## 0. Legenda

**Status**

| Símbolo | Significado |
|---|---|
| ✅ | Concluído e validado |
| 🟡 | Parcial — parte aplicada, resta pendência |
| ⏸️ | Aguardando decisão do autor (bloqueia a execução) |
| ⬜ | Pendente — não iniciado |
| 🔵 | Opcional / sugestão |

**Gravidade** (conforme anexo do parecer): `Crítico`, `Maior`, `Menor`, `Sugestão`.

**IDs:** `PAR-NN` corresponde exatamente ao comentário `NN` da seção 3 do parecer, para permitir a carta-resposta exigida ao final.

---

## 1. Painel de controle dos 29 itens

| ID | Grav. | Comentário (resumo) | Status | Evidência / pendência |
|---|---|---|---|---|
| PAR-01 | Maior | Resumo sem números/geometria/pressão e diz que o MHA "reconstrói campos locais", contradizendo o escopo de ordem zero; título "tubo" × "vaso" | ✅ | `main.tex:245-249` e abstract `:254-259` reescritos (geometria, p, 200 células, erros, tempos, FS, massa, rigidez, limitação de ordem zero); título mantido ("tubo" = modelo, "vaso" = estrutura); validado pelo autor |
| PAR-02 | Menor | Uniformizar "Weslley da Silva Assis" × "Weslley Luiz da Silva Assis"; preencher data da defesa e ficha catalográfica | ⬜ | `main.tex:103`, `agradecimentos.tex:6`, `folha_aprovacao.tex:25`, `ficha_catalografica.tex` |
| PAR-03 | Menor | Tratar 2,86 como contraste **moderado**, não "razão de rigidez severa" | ⬜ | `01_introducao.tex:16` |
| PAR-04 | Menor | UG-27/NR-13 não usados no estudo; cilindro de 18 mm fora da NR-13; conferir mínimo de 4,8 mm do UG-16 | ⬜ | `02_revisao_bibliografica.tex:122-143` |
| PAR-05 | Maior | Seção 2.3 (CLT/FSDT/ZZT) com fontes inadequadas e eixo errado: reorganizar em torno do salto de ε_rr, não de γ_rz | ⬜ | `02_revisao_bibliografica.tex:467-492`; cita Bakhvalov/Logg para ZZT |
| PAR-06 | Menor | Eq. 2.35 com ⟨ν⟩² (incorreta); texto com 10 MPa em vez de 30 MPa | ⬜ | `02_revisao_bibliografica.tex` (Eq. 2.35 e Seção 2.3.2) |
| PAR-07 | Maior | Mistura normas C(Ω), L2 e H1; conclui "assintoticamente exata para projeto"; Guinovart (2015) e Cioranescu & Donato sem correspondência | ⬜ | `02_revisao_bibliografica.tex:570-584` |
| PAR-08 | Menor | Afirmação sobre Abaqus/Ansys "caixa-preta" e "frações de segundo contra horas" sem fonte | ⬜ | `02_revisao_bibliografica.tex:695-705` |
| PAR-09 | Maior | Eqs. 3.62 e 3.63 erradas: Ĉ11 nos três termos, Ĉ12 u/r omitido, solução A r + B/r em vez de A r^k + B r^-k | ✅ | `03_1_equilibrio.tex:566-590`: ODE com Ĉ22, CC com Ĉ12 u/r, Euler–Cauchy e u₀ = A r^k + B r^−k; render confirmado; validado pelo autor |
| PAR-10 | Maior | Ĉ22 apresentada como "famosa relação de Backus" sem dedução; Ĝ por analogia; Eq. 3.71 exige componentes não fornecidas | ✅ | `03_1_equilibrio.tex:500-537` (dedução de Ĉ22 pela média de σ_θθ, Eqs. 3.58-3.62), `:546` (dedução de Ĝ), `:494` (denominador C₁₁⁽²⁾), `:390` (sem "Objetivo B.4"), `:672` (componentes que alimentam o solver); renumerado (+5 a partir da Eq. 3.58 do parecer); validado pelo autor |
| PAR-11 | Maior | Rótulo "estado plano de deformação generalizada" (ε_zz constante) × código que impõe ε_zz = 0 | ⬜ | `03_1_equilibrio.tex:86,102`; `04_mef.tex:37`; `05_resultados.tex:15`; `06_conclusao.tex:72` |
| PAR-12 | Maior | Contradição malha conforme × mapeamento implícito; `int()` trunca a fração; testar V1 ≠ 0,5 | ⬜ | `04_mef.tex:217-262` (texto diz "exatamente" e "int()") |
| PAR-13 | Maior | Malha descrita (4.000 radiais, 80.000 triângulos) incompatível com Tabela 7 (17.622 DOFs); sem estudo de convergência | ⬜ | `04_mef.tex` (Seção 4.1.3); `05_resultados.tex:361`; Tabela 7 |
| PAR-14 | Maior | `main.py` não fornecido; faltam versão do FEniCS, solver, tolerância, máquina e forma de cálculo dos erros | ⬜ | `04_mef.tex` (1º parágrafo); apêndice/repositório |
| PAR-15 | Maior | Três versões do erro de Lamé (10^-14, seis casas, 10^-12 mm); P1 não dá erro de máquina; falta curva L2/L∞ | ⬜ | `05_resultados.tex` (Seção 5.1.3); `06_conclusao.tex:24,42` |
| PAR-16 | Maior | "Proibitiva em RAM" × solução exata em camadas barata; adotar a solução em camadas como referência principal | ⬜ | `01_introducao.tex:32`; `05_resultados.tex:361` |
| PAR-17 | Maior | "Passa exatamente pelo ponto médio geométrico"; MHA superestima u de forma sistemática; faltam gráficos de σ_θθ, Von Mises e ε_rr do MEF-D | 🟡 | Texto da conclusão já corrigido (`06:28`); `05_resultados.tex:175` ainda "ponto médio"/"absoluto rigor"; gráficos ausentes |
| PAR-18 | Maior | "Confirma com rigor o teorema em Sobolev"; 0,0250% é erro de deslocamento e só vale ≥ 80 células; falta erro em tensão local | 🟡 | `06_conclusao.tex:28,45` já com 10 células; `05_resultados.tex:345` ainda "confirma com rigor"; erro em tensão ausente |
| PAR-19 | Maior | Tabela 7 sem repetição/desvio, mistura montagem e solução; "Redução (%)" segue o tempo, não os DOFs; speedup e 0,10 s inconsistentes | 🟡 | `06_conclusao.tex:28,56` já com 0,010 s e 25,1×; Tabela 7 e metodologia de medição pendentes |
| PAR-20 | **Crítico** | σ_y do aço 400 → 260 MPa; refazer Tabelas 8 e 9, P_y, W_ef e conclusões | ✅ | Tabela 3 e texto com 260/240 MPa; `05:401-452`; `06:28-56`; build validado |
| PAR-21 | **Crítico** | Rigidez específica com três módulos diferentes (Ĉ11, E, Ĉ22); refazer com critério único | ✅ | `05:454-466` com C₂₂ para todos; Al 103,7 GPa; composto −10,3% vs Al e 99,84% do aço; Eq. 5.21; build 104 p., 0 erros |
| PAR-22 | Maior | Composto quase 2× a massa do alumínio; FS de fase não mede a estrutura; justificar o composto por algo que o estudo mostre | ✅ | `05:444-452`: W_ef, σ_y/ρ, FS 1,13, igual FS e motivação por H₂/corrosão/otimização |
| PAR-23 | Menor | Tabela 5 sem coluna de fase (duas linhas "Parede Interna"); Eqs. 5.13-5.15 com notação trocada e σ_zz sem declarar ε_zz = 0 | ⬜ | `05_resultados.tex:275-285` (Tabela 5); `05:225-251` (Eqs. 5.13-5.15) |
| PAR-24 | Maior | Frases além do estudo ("madura, segura", "assintoticamente exata para fadiga"); conclusão cortada em "erro < 0,06" | 🟡 | `05:466` e `06:96` reescritos; resta `05:367` ("assintoticamente exata para o projeto, análise de fadiga") |
| PAR-25 | Menor | Retirar "fadiga interlaminar"; incluir limitações Fe-Al (intermetálicas), fabricação de 400 camadas de 5 µm e campo da NR-13 | 🟡 | Menção a fadiga interlaminar removida; `06:70-78` ainda sem os três pontos |
| PAR-26 | Sugestão | Varreduras de V1, razão de módulos e R/t com mapa de erro da solução exata em camadas | 🔵 | Opcional; depende de PAR-16 |
| PAR-27 | Menor | Referências internas quebradas: Eq. (2.2.1), "(Objetivo B.4)", "Seção 4.3", Seção 3.4 × 3.6-3.10, 3.3 × 3.4; lista de tabelas começa na 3; Figuras 2 e 4 | ⬜ | `03_1:390`; `05:358`; `02:564`; lista de tabelas; `Figura 2` sem fonte; legenda da Figura 4 |
| PAR-28 | Menor | 17 referências, majoritariamente livros-texto; faltam ZZT, cascas/cilindros laminados e anisotropia cilíndrica; "Taylor & Framcis" | ⬜ | `LaTeX/bibliografia.bib`; `RMJones2018` |
| PAR-29 | Menor | Tom promocional e palavras absolutas; erros de digitação; Capítulo 6 e legendas 5-7 sem acentos; chamar o TCC de "tese" | 🟡 | Ainda: `05:444` "imbatível", `05:175` "absoluto rigor", `05:367`, `02:699` "blinda"; `01:9` "demonstran"; `02:570` "solution"; Cap. 6 quase todo sem acentos |

**Resumo do painel:** 6 concluídos (01, 09, 10, 20, 21 e 22), 6 parciais (17, 18, 19, 24, 25 e 29), 16 pendentes e 1 opcional (26).

---

## 2. Detalhamento dos concluídos e parciais

### PAR-20 — Limite de escoamento e Tabelas 8/9 ✅
- **Decisão:** σ_y = **260 MPa** para o aço ASTM A516/A516M Gr. 70 (38 ksi mínimo) e **240 MPa** para o alumínio ASTM B209/B209M 6061-T6 (35 ksi mínimo). O valor anterior de 270 MPa para o alumínio era um valor de IA, sem fonte.
- **Aplicado:** Tabela 3 e texto do Cap. 4 com as duas fontes (`astm_a516`, `ASTM_B209_2021`); `05:267-273` com FS aço 1,13 e Al 2,69; Tabela 8 (FS 1,63 / 1,51 / 1,13 / 2,69); Tabela 9 (P_y 49,04 / 45,42 / 33,93 MPa; W_ef 50,03 / 133,86 / 51,44); conclusão e Tabela-resumo reconciliadas.
- **Números-chave:** massa linear 0,9802 / 0,3393 / 0,6597 kg/m; alívio de massa 32,69% a espessura constante; +2,81% em W_ef; a igual FS = 1,5 o composto é ~18,5% mais pesado que o aço.
- **Ressalva:** a comparação explícita com a tensão admissível do ASME (pedida no fim do item 20) fica acoplada ao PAR-04.

### PAR-21 — Rigidez específica com critério único ✅
- **Critério:** C₂₂ para todos; nas fases isotrópicas, C₂₂ = C₁₁ = λ + 2μ. Não se compara o E de uma fase com um componente do tensor efetivo da outra.
- **Valores:** aço 3,452×10⁷; alumínio 3,841×10⁷; composto 3,446×10⁷ m²/s².
- **Resultado:** o composto fica **10,3% abaixo do alumínio** (cai o "32,9% mais rígido"); os 99,84% do aço permanecem como igualdade, não como ganho. A anisotropia é discutida: com Ĉ₁₁ = 149,74 GPa, a rigidez específica cairia para 2,85×10⁷.
- **Arquivos:** `05:380` (definição de K_g), `05:454-466`; `06:65` (comentário atualizado).

### PAR-22 — Justificativa do composto ✅
- `05:444-452` reconhece que o alumínio é superior em resistência específica, que o FS de fase não mede a estrutura e que o composto só se justifica por requisitos não quantificados (H₂, corrosão, custo) ou por otimização de V1/espessura sob FS ≥ 1,5.

### PAR-01 — Resumo ✅ / PAR-09 — Eqs. 3.62/3.63 ✅
- Resumo e abstract reescritos com números (ver Bloco A); título oficial mantido ("tubo" = modelo resolvido, "vaso" = estrutura).
- Eqs. 3.62/3.63 corrigidas com derivação inline (Lei de Hooke efetiva, cancelamento dos termos em Ĉ12, Euler–Cauchy); numeração preservada.

### PAR-10 — Dedução de Ĉ22 ✅
- Ĉ22 deduzida pela média de ⟨σ_θθ⁽⁰⁾⟩ usando χ⁽¹⁾/χ⁽²⁾ já resolvidos (Eq. 3.58 vira consequência); removidos "famosa relação de Backus" e "simplifica-se no código".
- Ĝ deduzido do problema de célula antiplano (Reuss); Eq. 3.56 com denominador errado corrigida (C₁₁⁽¹⁾ → C₁₁⁽²⁾ no 2º termo).
- Após a Eq. 3.71: só Ĉ11, Ĉ12, Ĉ22 governam o deslocamento sob εzz = 0, γrz = 0; Ĉ13/Ĉ23/Ĉ33 não determinados e não usados (FS vêm das tensões locais do MEF-D); código completa a matriz só para montar σzz. Validado pelo autor (10/12/2026).
- **SAF tripla (10/12/2026, pedido do autor):** Seção 3.3 abre com as expansões de deslocamento, deformação e tensão em um único display numerado (`eq:asymptotic_expansions`, Eq. 3.24), notação harmonizada para u^ε/ε^ε/σ^ε; remissões quebradas a `eq:saf_u` corrigidas. Aguarda validação.
- **Renumeração (10/12/2026):** os 5 displays inseridos (4 na dedução de Ĉ22 + Lei de Hooke efetiva na 3.5) foram numerados, seguindo a convenção do documento. Mapa parecer → revisado: Eq. 3.58 (Ĉ22) → **3.62**; Eqs. 3.62/3.63 (homogeneizada/CC) → **3.67/3.68**; Eq. 3.71 (matriz constitutiva) → **3.76**; daí em diante, +5 em todo o documento. A carta-resposta deve citar a nova numeração com o mapa.

### PAR-24 — Tom e fecho das conclusões 🟡
- `05:466` substituiu "alternativa madura, segura e de elevada eficiência" pela contribuição metodológica.
- `06:96` reescrito e com `%` escapado; frase final fechada.
- **Resta:** `05:367` ainda diz "assintoticamente exata para o projeto, análise de fadiga e otimização".

### PAR-17 / PAR-18 / PAR-19 — Correções já feitas na conclusão 🟡
- `06:28`: "ponto médio das oscilações" → "aproxima o campo de deslocamentos"; "2 células" → "10 células"; `0,10 s` → `0,010 s`.
- **Resta no corpo do Cap. 5:** `05:175` ("ponto médio geométrico", "absoluto rigor"), `05:345` ("confirma com rigor"), Tabela 7 e ausência dos gráficos/erro em tensão local.

---

## 3. Pendentes — ordem de execução proposta

### Bloco A — Crítico (visibilidade e conclusões)

1. **PAR-01 — Resumo. ✅** Objetivo, geometria (`R_int` 9,0 mm, `t` 2,0 mm), `p` 30 MPa, 200 células, erro `L²` 0,4968% → 0,0250%, tempos 0,010 vs 0,250 s, FS 1,13/2,69, +18,5% a igual FS, −10,3% de rigidez específica; sem "reconstruir os campos locais" nem "deformação plana generalizada"; "tubo × vaso" resolvido como costado/tubo do vaso. Abstract espelhado. Validado pelo autor.
2. **PAR-21 — Rigidez específica com critério único. ✅**
   - **Aplicado:** C₂₂ para todos (nas fases isotrópicas, C₂₂ = C₁₁ = λ + 2μ); alumínio com 103,7 GPa. `05:380` e `05:454-466`.
   - **Valores:** aço 3,452×10⁷; alumínio 3,841×10⁷; composto 3,446×10⁷ m²/s².
   - **Leitura:** o composto fica 10,3% abaixo do alumínio; os 99,84% do aço permanecem (igualdade, não ganho). O "ganho efetivo da hibridização" foi removido.
   - **Nota:** o parecer diz que os 99,84% "deixam de ser um resultado", mas com C₂₂ para todos eles permanecem; o que cai é a comparação com o alumínio. Para eliminá-los seria preciso usar C₁₁ também para o composto (2,85×10⁷), misturando componentes — opção descartada.

### Bloco B — Teoria (prioridade 3 do parecer)
3. **PAR-09 — Eqs. 3.62/3.63. ✅** Ĉ11 u'' + Ĉ11 u'/r − Ĉ22 u/r² = 0; u = A r^k + B r^-k, k = √(Ĉ22/Ĉ11) ≈ 1,0992; CC Ĉ11 u' + Ĉ12 u/r = −p. Validado pelo autor.
4. **PAR-10 — Dedução de Ĉ22 ✅** pela média de σ_θθ (`03:500-537`, Eqs. 3.58-3.62); Ĝ deduzido (`03:546`); Eq. 3.56 corrigida (denominador Ĉ₁₁⁽²⁾); componentes do solver declarados após a Eq. 3.76 (`03:672`). Renumerado: parecer 3.58→3.62, 3.62/3.63→3.67/3.68, 3.71→3.76. Validado pelo autor.
5. **PAR-11 — Rótulo ε_zz = 0** em todo o texto **ou** resolver tampos fechados e discutir o efeito no FS.

### Bloco C — Metodologia e números (prioridade 4)
6. **PAR-16 — Solução exata em camadas** como referência principal; MEF-D como verificação.
7. **PAR-13 / PAR-12 — Malha:** dizer qual malha gerou cada tabela/figura, estudo de convergência, resolver a contradição `int()` × mapeamento e testar V1 ≠ 0,5.
8. **PAR-19 — Tempos:** repetições com desvio, separar montagem/solução, recalcular a coluna de redução por DOFs.
9. **PAR-15 — Erros L2/L∞** com curva de refinamento e verificação com duas camadas.
10. **PAR-14 — Código** em apêndice ou repositório, com versão do FEniCS, solver, tolerância e máquina.

### Bloco D — Resultados e discussão (prioridade 5)
11. **PAR-17 / PAR-18** — gráficos MEF-D × reconstrução (σ_θθ, Von Mises, ε_rr) e erro em tensão local para 2-200 células.
12. **PAR-23** — coluna de fase na Tabela 5; uniformizar Eqs. 5.13-5.15; declarar ε_zz = 0 em σ_zz = ν(σ_rr + σ_θθ).
13. **PAR-25** — limitações Fe-Al, 400 camadas de 5 µm e NR-13.
14. **PAR-24** — fechar o "assintoticamente exata" remanescente.

### Bloco E — Literatura e redação (prioridade 5 + ajustes pontuais)
15. **PAR-05 / PAR-06 / PAR-07 / PAR-08** — revisão bibliográfica e citações.
16. **PAR-03 / PAR-04** — contraste moderado; UG-27/NR-13/UG-16.
17. **PAR-02 / PAR-27 / PAR-28 / PAR-29** — orientador, data/ficha, referências internas, base bibliográfica, tom/acentos/digitação.
18. **PAR-26** — opcional, ao final.

---

## 4. Resumo para a banca (rascunho de e-mail)

> **Status:** rascunho editável, ordenado por relevância para a banca (resumo → avaliação estrutural → conclusões → teoria). Substituir cada `[…]` pelo resultado fechado e apagar os itens ainda não concluídos antes do envio. Manter no máximo uma página.

**Assunto:** TCC — versão revisada e resposta ao parecer

Prezados membros da banca,

Agradeço a avaliação e apresento, de forma sintética, as correções incorporadas à versão revisada, começando pelas páginas que estruturam a leitura do trabalho.

1. **Resumo (item 1).** O resumo foi reescrito: agora informa geometria (raio interno de 9,0 mm, parede de 2,0 mm, 200 células, frações iguais), pressão de projeto (30 MPa), método e resultados quantitativos (erro L² de 0,4968% a 0,0250%, tempos de 0,010 s vs. 0,250 s, fatores de segurança e massa). Foi removida a afirmação de reconstrução de campos locais, incompatível com o escopo de ordem zero adotado, e explicitado que o campo local de tensões não é reconstruído neste trabalho.
2. **Avaliação estrutural do compósito (itens 20, 21 e 22).** Os limites de escoamento foram corrigidos com fonte normativa (aço A516 Gr. 70: 260 MPa; alumínio 6061-T6: 240 MPa) e as Tabelas 8 e 9 refeitas (FS mínimo do composto de 1,13, governado pela fase de aço; P_y e W_ef recalculados). A comparação de massa passou a declarar o critério: a espessura constante, o alívio é de 32,69%, mas sob igual fator de segurança (FS = 1,5) o composto é cerca de 18,5% mais pesado que o aço. A rigidez específica foi refeita com critério único (C₂₂ para os três materiais): o composto fica 10,3% abaixo do alumínio e praticamente igual ao aço, sem ganho atribuível à hibridização. Com isso, cai a tese de superioridade/segurança do composto frente às fases isoladas.
3. **Conclusões (item 24).** As conclusões foram reescritas para vincular cada afirmação a um resultado do Capítulo 5 e enquadrar a contribuição como metodológica — a reprodução do modelo detalhado pelo MHA de ordem zero, com erro controlado e menor custo, habilitando otimização —, removendo afirmações que excediam o evidenciado (segurança do projeto, fadiga, prontidão para projeto).
4. **Formulação (itens 9 e 10).** As equações homogeneizadas foram corrigidas (Ĉ11 u'' + Ĉ11 u'/r − Ĉ22 u/r² = 0; condições de contorno com o termo Ĉ12 u/r; solução A r^k + B r^−k, k ≈ 1,0992), a SAF passou a ser apresentada para deslocamento, deformação e tensão, e Ĉ22 passou a ser deduzida pela média de σ_θθ, declarando-se quais componentes alimentam o solver. Na nova numeração, essas equações são as Eqs. (3.67) e (3.68).
5. **Metodologia e código (itens 13, 14, 16 e 19).** `[solução exata em camadas como referência, convergência de malha, tempos repetidos; código em apêndice/repositório]`

Os demais ajustes de redação, referências internas, acentuação e terminologia foram tratados ao longo do texto. Permaneço à disposição para esclarecimentos.

Atenciosamente,
Luiz Gustavo da Silva Pereira

**Versão ultracompacta (5 linhas, se a banca preferir):**
- Item 1: resumo reescrito com geometria, pressão, resultados e limitação de ordem zero.
- Itens 20/22/21: σ_y normativo (260/240 MPa), Tabelas 8/9 refeitas (FS mín. 1,13; +18,5% de massa a igual FS) e rigidez específica com C₂₂ único (−10,3% vs. Al).
- Item 24: conclusões reenquadradas como contribuição metodológica, sem extrapolações.
- Itens 9/10: SAF tripla, Eqs. homogeneizadas corrigidas e Ĉ22 deduzida.
- Itens 13/14/16/19: `[referência em camadas, convergência, tempos repetidos, código]`.

---

## 5. Decisões fixadas (não reabrir sem motivo)

| Tema | Decisão |
|---|---|
| σ_y do aço | 260 MPa — ASTM A516/A516M Gr. 70, mínimo de 38 ksi (`astm_a516`, 2017) |
| σ_y do alumínio | 240 MPa — ASTM B209/B209M 6061-T6, mínimo de 35 ksi (`ASTM_B209_2021`) |
| Comparação de massa | Sempre declarar o critério: espessura constante (32,69%) ou igual FS (+18,5%) |
| FS de referência | 1,5; o FS por fase não representa a configuração (FS_min = 1,13) |
| Enquadramento | Contribuição **metodológica**: o MHA reproduz o MEF-D e habilita otimização; não é proposta de projeto superior |
| Item 21 | Adotado **C₂₂ para todos** (Al 103,7 GPa); composto 10,3% abaixo do Al e 99,84% do aço (igualdade, não ganho) |
| Código | Não alterar o repositório para pós-processar FS; reutilizar funções existentes de `main.py` |

---

## 6. Como manter este backlog

**Critério de priorização (fixado em 10/12/2026):** a ordem combina (i) gravidade atribuída pelo parecer, (ii) dependência entre itens e (iii) **visibilidade × custo** — itens que a banca lê primeiro (resumo, conclusões, tabelas-chave) vêm antes de correções internas de mesmo porte. O resumo (PAR-01) foi promovido ao início por esse critério: é a primeira página lida, estava desbloqueado e contradizia o escopo de ordem zero.

1. Ao concluir um item, mudar o status para ✅ e registrar a evidência (arquivo:linha + número).
2. Ao concluir um bloco, atualizar a seção 4 (resumo para a banca) — é a única parte que sai do repositório.
3. Ao final, gerar a **carta de resposta** exigida pelo parecer: uma linha por `PAR-NN`, com local da alteração.
4. Compilar o PDF apenas ao fechar um bloco que introduza `\cite`, `\label`, `\ref`, `\footnote` ou ambiente novo.
