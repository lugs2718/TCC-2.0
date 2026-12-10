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
| PAR-01 | Maior | Resumo sem números/geometria/pressão e diz que o MHA "reconstrói campos locais", contradizendo o escopo de ordem zero; título "tubo" × "vaso" | ⬜ | `main.tex:246` ainda "reconstruir os campos locais"; sem geometria, pressão ou resultados numéricos |
| PAR-02 | Menor | Uniformizar "Weslley da Silva Assis" × "Weslley Luiz da Silva Assis"; preencher data da defesa e ficha catalográfica | ⬜ | `main.tex:103`, `agradecimentos.tex:6`, `folha_aprovacao.tex:25`, `ficha_catalografica.tex` |
| PAR-03 | Menor | Tratar 2,86 como contraste **moderado**, não "razão de rigidez severa" | ⬜ | `01_introducao.tex:16` |
| PAR-04 | Menor | UG-27/NR-13 não usados no estudo; cilindro de 18 mm fora da NR-13; conferir mínimo de 4,8 mm do UG-16 | ⬜ | `02_revisao_bibliografica.tex:122-143` |
| PAR-05 | Maior | Seção 2.3 (CLT/FSDT/ZZT) com fontes inadequadas e eixo errado: reorganizar em torno do salto de ε_rr, não de γ_rz | ⬜ | `02_revisao_bibliografica.tex:467-492`; cita Bakhvalov/Logg para ZZT |
| PAR-06 | Menor | Eq. 2.35 com ⟨ν⟩² (incorreta); texto com 10 MPa em vez de 30 MPa | ⬜ | `02_revisao_bibliografica.tex` (Eq. 2.35 e Seção 2.3.2) |
| PAR-07 | Maior | Mistura normas C(Ω), L2 e H1; conclui "assintoticamente exata para projeto"; Guinovart (2015) e Cioranescu & Donato sem correspondência | ⬜ | `02_revisao_bibliografica.tex:570-584` |
| PAR-08 | Menor | Afirmação sobre Abaqus/Ansys "caixa-preta" e "frações de segundo contra horas" sem fonte | ⬜ | `02_revisao_bibliografica.tex:695-705` |
| PAR-09 | Maior | Eqs. 3.62 e 3.63 erradas: Ĉ11 nos três termos, Ĉ12 u/r omitido, solução A r + B/r em vez de A r^k + B r^-k | ⬜ | `03_1_equilibrio.tex` (Seção 3.5) |
| PAR-10 | Maior | Ĉ22 apresentada como "famosa relação de Backus" sem dedução; Ĝ por analogia; Eq. 3.71 exige componentes não fornecidas | ⬜ | `03_1_equilibrio.tex:390` ("Objetivo B.4"), Eq. 3.58/3.71 |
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

**Resumo do painel:** 3 concluídos (20, 21 e 22), 6 parciais (17, 18, 19, 24, 25 e 29), 19 pendentes e 1 opcional (26).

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

### PAR-24 — Tom e fecho das conclusões 🟡
- `05:466` substituiu "alternativa madura, segura e de elevada eficiência" pela contribuição metodológica.
- `06:96` reescrito e com `%` escapado; frase final fechada.
- **Resta:** `05:367` ainda diz "assintoticamente exata para o projeto, análise de fadiga e otimização".

### PAR-17 / PAR-18 / PAR-19 — Correções já feitas na conclusão 🟡
- `06:28`: "ponto médio das oscilações" → "aproxima o campo de deslocamentos"; "2 células" → "10 células"; `0,10 s` → `0,010 s`.
- **Resta no corpo do Cap. 5:** `05:175` ("ponto médio geométrico", "absoluto rigor"), `05:345` ("confirma com rigor"), Tabela 7 e ausência dos gráficos/erro em tensão local.

---

## 3. Pendentes — ordem de execução proposta

### Bloco A — Crítico (fecha as conclusões)

1. **PAR-21 — Rigidez específica com critério único. ✅**
   - **Aplicado:** C₂₂ para todos (nas fases isotrópicas, C₂₂ = C₁₁ = λ + 2μ); alumínio com 103,7 GPa. `05:380` e `05:454-466`.
   - **Valores:** aço 3,452×10⁷; alumínio 3,841×10⁷; composto 3,446×10⁷ m²/s².
   - **Leitura:** o composto fica 10,3% abaixo do alumínio; os 99,84% do aço permanecem (igualdade, não ganho). O "ganho efetivo da hibridização" foi removido.
   - **Nota:** o parecer diz que os 99,84% "deixam de ser um resultado", mas com C₂₂ para todos eles permanecem; o que cai é a comparação com o alumínio. Para eliminá-los seria preciso usar C₁₁ também para o composto (2,85×10⁷), misturando componentes — opção descartada.

### Bloco B — Teoria (prioridade 3 do parecer)
2. **PAR-09 — Eqs. 3.62/3.63:** Ĉ11 u'' + Ĉ11 u'/r − Ĉ22 u/r² = 0; u = A r^k + B r^-k, k = √(Ĉ22/Ĉ11) ≈ 1,0992; CC Ĉ11 u' + Ĉ12 u/r = −p.
3. **PAR-10 — Dedução de Ĉ22** pela média de σ_θθ; indicar quais componentes entram no solver (Ĝ, Ĉ13, Ĉ23, Ĉ33 não são usados).
4. **PAR-11 — Rótulo ε_zz = 0** em todo o texto **ou** resolver tampos fechados e discutir o efeito no FS.

### Bloco C — Metodologia e números (prioridade 4)
5. **PAR-16 — Solução exata em camadas** como referência principal; MEF-D como verificação.
6. **PAR-13 / PAR-12 — Malha:** dizer qual malha gerou cada tabela/figura, estudo de convergência, resolver a contradição `int()` × mapeamento e testar V1 ≠ 0,5.
7. **PAR-19 — Tempos:** repetições com desvio, separar montagem/solução, recalcular a coluna de redução por DOFs.
8. **PAR-15 — Erros L2/L∞** com curva de refinamento e verificação com duas camadas.
9. **PAR-14 — Código** em apêndice ou repositório, com versão do FEniCS, solver, tolerância e máquina.

### Bloco D — Resultados e discussão (prioridade 5)
10. **PAR-17 / PAR-18** — gráficos MEF-D × reconstrução (σ_θθ, Von Mises, ε_rr) e erro em tensão local para 2-200 células.
11. **PAR-23** — coluna de fase na Tabela 5; uniformizar Eqs. 5.13-5.15; declarar ε_zz = 0 em σ_zz = ν(σ_rr + σ_θθ).
12. **PAR-25** — limitações Fe-Al, 400 camadas de 5 µm e NR-13.
13. **PAR-24** — fechar o "assintoticamente exata" remanescente.

### Bloco E — Resumo, literatura e redação (prioridade 5 + ajustes pontuais)
14. **PAR-01** — reescrever o resumo com objetivo, método, geometria, pressão, resultados e limitação de ordem zero.
15. **PAR-05 / PAR-06 / PAR-07 / PAR-08** — revisão bibliográfica e citações.
16. **PAR-03 / PAR-04** — contraste moderado; UG-27/NR-13/UG-16.
17. **PAR-02 / PAR-27 / PAR-28 / PAR-29** — orientador, data/ficha, referências internas, base bibliográfica, tom/acentos/digitação.
18. **PAR-26** — opcional, ao final.

---

## 4. Resumo para a banca (rascunho de e-mail)

> **Status:** rascunho editável. Substituir cada `[…]` pelo resultado fechado e apagar os itens ainda não concluídos antes do envio. Manter no máximo uma página.

**Assunto:** TCC — versão revisada e resposta ao parecer

Prezados membros da banca,

Agradeço a avaliação e apresento, de forma sintética, as correções incorporadas à versão revisada, na ordem das cinco prioridades do parecer.

1. **Limite de escoamento e fatores de segurança (itens 20 e 22).** Adotou-se σ_y = 260 MPa para o aço A516 Gr. 70 e 240 MPa para o alumínio 6061-T6, com fontes ASTM. As Tabelas 8 e 9 foram refeitas: FS de 1,63 (aço), 1,51 (alumínio) e 1,13 (composto); P_y de 49,04, 45,42 e 33,93 MPa; W_ef de 50,03, 133,86 e 51,44. O texto agora explicita que o FS de 1,13 governa o composto e que a comparação a espessura constante é enviesada; a igual FS = 1,5 o composto é ~18,5% mais pesado que o aço.
2. **Rigidez específica (item 21).** A comparação passou a usar um único módulo, C₂₂ (igual a C₁₁ nas fases isotrópicas). O composto fica 10,3% abaixo do alumínio (3,446 vs 3,841×10⁷ m²/s²) e praticamente igual ao aço (99,84%); não há ganho de rigidez específica da hibridização.
3. **Equações 3.62/3.63 e dedução de Ĉ22 (itens 9 e 10).** `[equação corrigida e dedução incluída]`
4. **Solução exata em camadas, malha e tempos (itens 13, 16 e 19).** `[referência principal, convergência e medições repetidas]`
5. **Resumo, conclusões e código (itens 1, 14 e 24).** `[resumo reescrito; código disponibilizado]` As conclusões já foram reescritas para vincular cada afirmação a um resultado do Capítulo 5 e para enquadrar a contribuição como metodológica.

Os demais ajustes de redação, referências internas, acentuação e terminologia foram tratados ao longo do texto. Permaneço à disposição para esclarecimentos.

Atenciosamente,
Luiz Gustavo da Silva Pereira

**Versão ultracompacta (5 linhas, se a banca preferir):**
- Itens 20/22: σ_y corrigido (260/240 MPa), Tabelas 8/9 e conclusões refeitas; FS mín. 1,13 e +18,5% de massa a igual FS.
- Item 21: rigidez específica com C₂₂ para todos; composto 10,3% abaixo do Al e 99,84% do aço, sem ganho da hibridização.
- Itens 9/10: Eqs. 3.62/3.63 corrigidas e Ĉ22 deduzida.
- Itens 13/16/19: solução exata em camadas como referência, convergência de malha e tempos repetidos.
- Itens 1/14/24: resumo e conclusões reescritos, código `[…]`; contribuição enquadrada como metodológica.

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

1. Ao concluir um item, mudar o status para ✅ e registrar a evidência (arquivo:linha + número).
2. Ao concluir um bloco, atualizar a seção 4 (resumo para a banca) — é a única parte que sai do repositório.
3. Ao final, gerar a **carta de resposta** exigida pelo parecer: uma linha por `PAR-NN`, com local da alteração.
4. Compilar o PDF apenas ao fechar um bloco que introduza `\cite`, `\label`, `\ref`, `\footnote` ou ambiente novo.
