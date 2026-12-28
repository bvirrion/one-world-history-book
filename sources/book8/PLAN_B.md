# Book 8, third B (chapters 13–25): plan

First stint, 2026-12-24. **[O]** = page opened in this stint; **[A]** = only its abstract or first page; everything else is *to open*, a lead and not a source.
Dates and figures without [O] or a data file come from general knowledge: each gets a ledger row before it is printed. Photograph names marked **[C]** were
seen in a Commons category list; the picture, its date and its licence are still to be checked.

**Data on disk, checked:** Maddison has all 46 countries of this third from 1950 (Indonesia 1949). WDI from 1960: population, life expectancy, child deaths, growth, cities,
exports; from 1970: school enrolment, oil rents, debt (not Chile, Malaysia, Singapore, Venezuela, South Africa). Consumer prices: no Argentina, Nicaragua or Venezuela; Brazil only
from 1981. WDI manufacturing shares of Brazil read 0.0 before 1980: not a value, do not plot. FAOSTAT here has cereals and potatoes only: no cocoa, coffee, palm oil or rubber. The loaders
for EIA (oil output) and US prices exist, but their files are not in this repository.

**Maps, checked by drawing the polygons.** Usable: India and Pakistan 1950; Israel's armistice lines 1950; Africa 1950 (the Gold Coast is a separate name); Indonesia and Malaysia 1965; southern Africa 1976.
To correct with `area()` or in words:
- Israel 1968–1982 is one polygon with Sinai, Golan, West Bank and Gaza: draw the 1950 lines, then the occupied territories hatched. The 1980 polygon still holds all Sinai, after the first withdrawals.
- Israel 1990 includes the West Bank, Gaza and the Golan without distinction: the same treatment.
- South Africa 1976 includes Namibia (South West Africa): hatch it. No homelands in the data.
- Iraq 1990 includes Kuwait: right for August 1990 to February 1991 only.
- Kashmir is drawn along the ceasefire line as if settled: hatch the former princely state from "Kashmir and Jammu" (1947).

## 13. The partition of India (`13-partition-india`)

1. (a) *Two demands*: elections of 1945–46, the Cabinet Mission plan of 1946, Direct Action Day in Calcutta (August 1946), Noakhali, Bihar, Punjab in March 1947; what Congress, the League, the Sikhs, the
   princes and an indebted Britain each wanted. (b) *Ten weeks*: Attlee's date of June 1948, the plan of 3 June, 15 August; votes in the assemblies, dividing army, debts, rolling stock and files. (c) *The line*:
   Radcliffe's five weeks, 1941 census, canals, award published 17 August. (d) *Flight and killing*: Punjab, trains, refugee columns, abducted women, Delhi, Bengal's slower movement; camps, evacuee property, who paid.
   (e) *The princes*: Hyderabad, Junagadh, Kashmir: raid, accession, war, UN ceasefire of January 1949.
2. Map: India and Pakistan 1950 (`Map(60,98,5,38)`), Kashmir hatched, routes of refugees. Second map: Punjab (`Map(70,79,28.5,35)`) with rivers, Lahore, Amritsar, Gurdaspur, Ferozepur. Timeline: chronology 1940–1949.
3. Charts: migrants into and out of each side (Bharadwaj, Khwaja, Mian, cited); religious shares of districts of Punjab or of cities, 1941 and 1951 censuses (cited, to find).
4. Read closely: Radcliffe's Punjab report, 12 August 1947 [O] https://en.wikisource.org/wiki/Radcliffe_Award/Report_of_the_Punjab_Boundary_Commission (British government paper: Crown copyright expired). Set: Attlee's statement, 3 June 1947 [O]
   https://api.parliament.uk/historic-hansard/commons/1947/jun/03/india-transfer-of-power; Jinnah, 11 August 1947 [O] http://www.pakistani.org/pakistan/legislation/constituent_address_11aug1947.html (d. 1948, public domain);
   Security Council resolution 47 on Kashmir [O] https://en.wikisource.org/wiki/United_Nations_Security_Council_Resolution_47; the migration table. Also open: the Bengal report [O], same work; the Independence Act [O] https://www.legislation.gov.uk/ukpga/Geo6/10-11/30/enacted.
5. Photographs: "A refugee train, Punjab, 1947.jpg", "A refugee camp, Punjab, 1947.jpg" [C]. No generated scene.
6. Defines: *dominion, partition, princely state, accession, evacuee property*. Recalls the League, Congress and the act of 1935 (Book 7 ch. 23), Bengal 1943 (Book 7 ch. 34). Leaves politics after 1949 to 14.
7. **Contested**: deaths; who made partition unavoidable (Jinnah's demand, Congress's refusal of a weak centre, British haste); whether the date cost lives. Read: Roberts on Mountbatten in *Eminent Churchillians* (conservative critic); Penderel Moon,
   *Divide and Quit* (an official on the spot); Jalal, *The Sole Spokesman* (review); Hill and others 2008 (abstract, doi 10.1080/00324720801955206).

## 14. India, Pakistan and Bangladesh to 1991 (`14-india-pakistan-bangladesh-1991`)

1. (a) *India votes*: constitution of 1950, 1951–52 election, states by language, Congress rule, war with China 1962, Emergency 1975–77 and the defeat of 1977, Punjab 1984 and the killings of Sikhs in Delhi, coalition of 1989. (b) *Pakistan*: late constitution, 1958, Ayub,
   East and West, 1970 election. (c) *1971*: 25 March, the army in the east, killings of Bengalis, attacks on Biharis, about ten million refugees, India's war of December, 93,000 prisoners (to source), Simla. (d) *Plans and licences*: second plan, public steel, licences and import
   quotas, growth near 3.5 % a year, Pakistan's faster 1960s, Bangladesh's famine of 1974 and garments. (e) *1991*: reserves for two weeks of imports, gold pledged, devaluation, end of most licences; not only a rupture, since changes began in the 1980s. A paragraph on Sri Lanka from 1983.
2. Map: South Asia 1972 (`Map(60,98,5,38)`), Bangladesh drawn from Pakistan 1950's eastern part, routes of refugees to West Bengal, Tripura, Assam. Timeline: time bars of civilian and army rule in three states, with wars.
3. Charts: GDP per person 1950–1991, India, Pakistan, Bangladesh, Indonesia (Maddison: India 987 in 1950, 2,062 in 1991; Pakistan 2,645); life expectancy 1960–1991 (WDI: India 45.6 to 58.6, Bangladesh 44.0 to 55.8).
4. Read closely: telegram of the American consulate in Dacca, 6 April 1971 [O] https://history.state.gov/historicaldocuments/frus1969-76v11/d19 (US government). Set: Singh's budget speech, 24 July 1991 [O] https://www.indiabudget.gov.in/doc/bspeech/bs199192.pdf
   (Indian government: short quotations); article 356 or 352 of the constitution (constitutionofindia.net [O], page to choose); Shenoy's note of dissent on the second plan, 1955 (to find); growth chart; refugee death table.
5. Photographs: "1971 Instrument of Surrender.jpg", "Bhakhra Nangal project visit of Jawaharlal Nehru, November 1953.jpg" [C].
6. Defines: *Emergency, licence system, import quota, martial law*. Recalls non-alignment (ch. 2) and planning (ch. 6). Leaves wheat and rice to 32, sterilisation figures to 34 (one sentence here), India's bomb of 1974 to 3.
7. **Contested**: deaths of 1971; what held growth down (controls, low exports, or the start from 1947); credit for 1991. Read: Bhagwati and Desai or Bhagwati's lectures, and Shenoy (classical liberal); Chakravarty or Nayyar on planning; Sarmila Bose and a critic of hers on 1971.

## 15. Israel, the Palestinians and the Arab states (`15-israel-palestinians-arab-states`)

1. (a) *1945–1949*: survivors in camps, immigration limits, attacks by the Irgun and Lehi, UNSCOP, resolution 181 and who accepted it, civil war, Deir Yassin and the Hadassah convoy, 14 May 1948, five armies, armistices. (b) *Two movements of people*: Palestinian refugees,
   causes by place and month (expulsion, fear, fighting, orders); Jews leaving Arab countries. (c) *Nasser, Suez, 1967*: canal nationalised, 1956, UNEF; May 1967 seen from Cairo, Jerusalem, Amman and Moscow; six days. (d) *Occupation, PLO, 1973*: Khartoum, resolution 242, Black September,
   Munich, settlements, October war. (e) *Peace with Egypt, war in Lebanon*: Sadat, Camp David, treaty of 1979; Lebanon's shares of power, 1975, Syria, 1982, Sabra and Shatila, Hezbollah, Taif 1989; intifada from 1987, Hamas, Madrid in October 1991.
2. Maps: Palestine under resolution 181 beside the armistice lines (own `area`s from the resolution's own boundary text; `Map(33.8,36.2,29.3,33.5)`); the region after June 1967 (`Map(31,37.5,27,34.5)`), hatched as said above. Timeline: chronology 1947–1991.
3. Charts: estimates of the refugees of 1948 side by side (cited: all four figures opened); GDP per person of Israel, Egypt, Jordan, Lebanon 1950–1991 (Maddison; Lebanon 8,397 in 1973, 3,086 in 1990).
4. Read closely: resolution 181, plan [O] https://avalon.law.yale.edu/20th_century/res181.asp (UN document). Set: Israel's declaration [O] .../israel.asp; Khartoum resolutions [O] .../khartoum.asp; resolution 242 [O] .../un242.asp; Palestinian charter of 1968, art. 9 [O]
   .../plocov.asp (one sentence); Camp David framework [O] .../campdav.asp; the UN Economic Survey Mission of 1949 on numbers [O] https://www.un.org/unispal/document/auto-insert-210462/. Hamas covenant of 1988 [O] .../hamas.asp, for the text.
5. Photographs: a refugee camp of 1948 and a transit camp (ma'abara) of the 1950s, one of each; "Flickr - Government Press Office (GPO) - Arab People fleeing.jpg" [C]; signing of the 1979 treaty.
6. Defines: *armistice line, refugee (UNRWA's definition), occupied territory, settlement, intifada, confessional system*. Recalls the mandate (Book 7 ch. 26), the Holocaust (Book 7 ch. 35). Leaves the embargo to 16, superpower talks of 1973 to 2.
7. **Contested**, the most of the third: causes and number of the 1948 flight; 1967, pre-emption or choice; Lebanon's dead. Read: Karsh [O] https://www.meforum.org/articles/2011/how-many-palestinian-arab-refugees-were-there; Morris, appendix 1 [A, first page]
   https://www.cambridge.org/core/books/abs/birth-of-the-palestinian-refugee-problem-revisited/appendix-1/B1F892429AEE9FFDB5B2B7750E02C10B; Khalidi or Masalha (review); Oren and a critic on 1967.

## 16. Oil and the Gulf (`16-oil-gulf`)

1. (a) *Concessions*: how one worked (area, years, royalty), seven companies, posted price, half and half in Venezuela 1948 and Saudi Arabia 1950 and who bore the tax. (b) *From OPEC to nationalisation*: price cuts of 1959–60, Baghdad 1960, Libya 1970, Tehran 1971, Iraq 1972, Saudi Aramco by stages.
   (c) *October 1973 to 1986*: the companies' price talks, 5 % cuts and embargo, $11.65 on 1 January 1974, 1979, North Sea and Alaska, Saudi cuts, collapse of 1986. (d) *What the money bought*: Saudi state, schools, foreign workers, Kuwait's fund, arms; Mecca 1979 (politics in 17).
   (e) *Kuwait*: Iraq's debts, quotas, 2 August 1990, coalition, who paid, 1991, Kurds and southern revolt, sanctions, fires.
2. Map: Gulf 1990 (`Map(38,62,12,38)`), fields and pipelines, Kuwait drawn alone, route of the ground offensive. Timeline: chronology 1933–1991.
3. Charts: crude price 1972–1991 (Statistics Norway's table from BP [O] https://www.ssb.no/a/en/static/ogintma_en/tab-2006-03-02-36-en.html: Arabian Light to 1985, Dubai after: say so); oil rents, Saudi Arabia, Iran, Iraq, Nigeria, Venezuela, % of GDP 1970–1991 (WDI: Saudi 25, 67, 70, 46).
4. Read closely: Prince Fahd's message to Kissinger, 23 October 1973, FRUS 1969–1976 XXXVI, doc. 224 [O] https://history.state.gov/historicaldocuments/frus1969-76v36/d224. Set: Kissinger's staff meeting of 18 October, on the 5 % cuts, doc. 220 [O] .../d220; Saunders's memorandum of 30 November on American options,
   doc. 255 [O] .../d255; Khartoum's paragraph on oil [O] (as in 15); a paper on Aramco's half-and-half tax of 1950 (three FRUS documents opened, not the right ones: to find); resolution 678 [O] https://en.wikisource.org/wiki/United_Nations_Security_Council_Resolution_678; price chart. Resolution 687 [O].
5. Photographs: "Aerial view of Dhahran in 1947.jpg", "KuwaitiOilFires-STS037-152-91-(2).jpg" (NASA) [C].
6. Defines: *concession, royalty, posted price, cartel, nationalisation, rent*. Recalls first oil (Book 7 ch. 26). Leaves Iran's oil of 1951 to 17, the war of 1973 to 15, inflation in rich countries to 31, slavery's end in Saudi Arabia (1962) to 12.
7. **Contested**: why prices quadrupled (embargo, cartel, dollar, demand near capacity); Iraq's reasons in 1990. Read: Adelman on the first price explosion (market economist); Yergin or Garavini; Blinder is read by C for 31.

## 17. Iran and political Islam (`17-iran-political-islam`)

1. (a) *Oil and the crown, 1951–1953*: Mosaddeq, the boycott, dissolved parliament, two attempts in August 1953; what the CIA and MI6, officers, clergy and bazaar each did. (b) *The Shah's reforms*: land, votes for women, literacy corps, growth, SAVAK, one party 1975. (c) *Ideas*: Khomeini's guardianship of the jurist,
   Shariati, Qutb in Egypt, Mawdudi. (d) *1978–79*: Qom, the Rex cinema fire, Jaleh Square, strikes in oil, departure, referendum, constitution, hostages, executions, war within the movement 1981. (e) *War with Iraq 1980–88*: aims, trenches, gas, tankers, Halabja, Anfal, who sold arms to whom; prison executions of 1988.
2. Map: Iran and Iraq 1980 (`Map(38,62,24,40)`, two polities), front lines, Kharg, Khorramshahr, Halabja, Qom. Timeline: chronology 1951–1989.
3. Charts: GDP per person, Iran and Iraq 1950–1991 (Maddison: Iran 8,706 in 1973, 5,620 in 1990; Iraq 10,165 in 1980, 1,519 in 1991); estimates of the war's dead (cited).
4. Read closely: Kermit Roosevelt's oral report, FRUS 1951–1954 Iran, doc. 307 [O] https://history.state.gov/historicaldocuments/frus1951-54IranEd2/d307 (US government; a participant praising his own work). Set: a telegram of 16–20 August 1953, doc. 285 [O]; the constitution, art. 5
   and 107 [O] https://www.constituteproject.org/constitution/Iran_1989 (revised text of 1989: find the 1979 wording); Human Rights Watch on Anfal [O] https://www.hrw.org/reports/1993/iraqanfal/ANFALINT.htm; a GDP chart; US documents on Iraq [O] https://nsarchive2.gwu.edu/NSAEBB/NSAEBB82/.
5. Photographs: "Dr Mohammad Mosaddeq.jpg", "Demonstration (17 Shahrivar).jpg" [C]. No generated scene.
6. Defines: *guardianship of the jurist, Islamism, theocracy, referendum, chemical weapon* (recalled from Book 7). Recalls the Muslim Brotherhood (Book 7 ch. 15). Leaves Afghanistan to 2 and 42, belief as such to 39.
7. **Contested**: 1953; how many died in 1978–79 and in the war; causes of the revolution. Read: Takeyh (Foreign Affairs or a review; the Hoover page tried is gone) or Bayandor; the reply [O] https://www.jadaliyya.com/Details/34442; Kurzman's book (review: his page closes itself to us); Milani or Cooper on the Shah.

## 18. The end of empire in Southeast Asia (`18-end-empire-southeast-asia`)

1. (a) *After Japan's surrender*: 17 August 1945, killings of the *bersiap*, Surabaya, British-Indian troops. (b) *Indonesia against the Netherlands 1945–1949*: Linggadjati, two offensives, village warfare, Madiun, American pressure through aid, transfer with a debt of 4.3 billion guilders (to source), West Irian 1962. (c) *Malaya*: Malayan
   Union, Emergency, New Villages, rubber and tin paying, elections, 1957. (d) *Philippines*: 4 July 1946, trade act and bases, Huk revolt. (e) *Burma*: Aung San, Panglong, his murder, January 1948, Karen revolt. *Compare*: who left when, and why (cost, force, allies, elections).
2. Map: Southeast Asia 1950 (`Map(92,142,-11,24)`), dates of independence typed in the chapter; Indonesia 1948, republic against Dutch-held land (both polygons checked). Timeline: time bars per country 1945–1963.
3. Charts: GDP per person 1950–1970, Indonesia, Malaysia, Philippines, Burma, Thailand (Maddison); deaths of the Emergency by group (cited).
4. Read closely: Dutch army and Republic in Security Council resolution 67 [O] https://en.wikisource.org/wiki/United_Nations_Security_Council_Resolution_67. Set: proclamation of 1945 (two sentences, our translation, text to find); Lords' debate on Malaya, 29 July 1957 [O]
   https://api.parliament.uk/historic-hansard/lords/1957/jul/29/federation-of-malaya-independence-bill; Burma bill, 5 November 1947, speeches for and against [O] https://api.parliament.uk/historic-hansard/commons/1947/nov/05/burma-independence-bill; US–Philippine treaty 1951 [O] https://avalon.law.yale.edu/20th_century/phil001.asp.
5. Photographs: "Indonesia declaration of independence 17 August 1945.jpg"; "10th May 1952 - This Horror Must End.jpg" (a newspaper page: rights and content to check first) [C]. Generated scene possible: a New Village behind its fence, 1951.
6. Defines: *decolonisation, federation, insurgency, resettlement (New Village), transfer of sovereignty*. Recalls Book 7 ch. 24, 28. Leaves Vietnam and Laos to 10, states after independence to 19.
7. **Contested**: Dutch "excesses" or a system; what defeated the guerrillas in Malaya. Read: Geersing or another Dutch critic of the KITLV–NIOD project; the project's own summary; Hack [O, cited in] https://www.ehm.my/publications/articles/the-emergency-1948%E2%80%931960-malayan-communist-party-strategies; Bennett on force.

## 19. Southeast Asia's new states (`19-southeast-asias-new-states`)

1. (a) *Sukarno's Indonesia*: 1955 election, regional revolts, Guided Democracy, Confrontation, prices up more than sixfold in 1965 (to source). (b) *1965–66*: the 30 September Movement and who stood behind it, the army, religious youth, killings by region, prisoners, foreign lists of names. (c) *Suharto*: technocrats, rice, oil, foreign capital,
   family firms, East Timor 1975. (d) *Malaysia and Singapore*: 1963, separation 1965, 13 May 1969, the New Economic Policy; Singapore's port, housing board, forced savings, one ruling party. (e) *Philippines, Thailand, Burma*: Marcos to 1986, Thai coups and factories, Ne Win's closed economy, 1988. ASEAN 1967.
2. Map: Southeast Asia 1965 (`Map(92,142,-11,24)`, five polities checked), provinces of the killings marked, East Timor. Timeline: chronology 1955–1991.
3. Charts: GDP per person 1950–1991, Singapore, Malaysia, Thailand, Indonesia, Philippines, Burma (Maddison: 22,666; 8,179; 7,385; 4,007; 3,502; 1,253 in 1990); share of manufacturing 1960–1990 (WDI: Malaysia 10 to 24, Thailand 13 to 27; Philippines missing).
4. Read closely: the editorial note on lists of names, FRUS 1964–1968 XXVI, doc. 185 [O] https://history.state.gov/historicaldocuments/frus1964-68v26/d185. Set: Lee Kuan Yew's press conference, 9 August 1965 [O] https://www.nas.gov.sg/archivesonline/data/pdfdoc/lky19650809b.pdf (copyright: two sentences); Cribb's
   account [O] https://insideindonesia.org/the-killings-of-1965-66 (two sentences); the East Timor estimate [O] https://hrdag.org/content/timorleste/Benetech-Report-to-CAVR.pdf; growth chart.
5. Photographs: "Commander of the Diponegoro Military Region Suharto.jpg", an early housing block ("HDB blocks in Dover.jpg" is recent: look for 1960s) [C].
6. Defines: *Guided Democracy, New Order, export processing zone, compulsory savings fund, communal violence*. Recalls 18. Leaves Vietnam and Cambodia to 10 and 11, the dispute on state-led growth to 30, rice to 32.
7. **Contested**: who planned 30 September; number killed; what growth came from; the New Economic Policy's effects. Read: Roosa and an account that holds the PKI's leaders responsible; Sowell or Bauer on Malaysia's quotas (classical liberal), and Faaland or Jomo.

## 20. The end of empire in Africa (`20-end-empire-africa`)

1. (a) *Why around 1960*: 1945, soldiers, towns, unions, cost of welfare and of force, American and Soviet attitudes, the UN; what governments in London, Paris, Brussels and Lisbon calculated. (b) *By votes*: Gold Coast 1948–1957, French referendum of 1958, Guinea. (c) *Algeria 1954–1962*: a million settlers, FLN, Philippeville, Algiers 1957, torture,
   FLN killings, regrouping camps, de Gaulle, OAS, Évian, flight, harkis. (d) *Kenya 1952–1960*: land, oaths, killings of loyalists and settlers, villages, camps, Hola. (e) *Congo 1960–1965*: Lumumba, army mutiny, Katanga, his murder, UN, Mobutu. (f) *Portugal's wars 1961–1975 and Rhodesia 1965–1980*.
2. Map: Africa with colonial rule in 1950 (`Map(-20,53,-36,38)`, polities checked) and years of independence typed in; Algeria and Kenya marked. Timeline: time bars of wars, marks for 1957, 1960, 1975, 1980.
3. Charts: number of independent African states by year 1950–1991 (own count from UN membership dates, cited); estimates of Algerian dead (cited).
4. Read closely: Commons debate on Hola, night of 27 July 1959, with Powell's speech, a government backbencher holding his own ministers responsible [O] https://api.parliament.uk/historic-hansard/commons/1959/jul/27/hola-camp-kenya-report. Set: FLN proclamation, 1 November 1954 [O] https://www.marxists.org/history/algeria/1954/proclamation.htm (find the French, translate);
   Évian, the French text [O] https://www.axl.cefan.ulaval.ca/afrique/algerie-accords_d%27Evian.htm (our translation); resolution 1514 and its debate [O] https://en.wikisource.org/wiki/United_Nations_General_Assembly_Resolution_1514; Ghana bill, 11 December 1956 [O]
   https://api.parliament.uk/historic-hansard/commons/1956/dec/11/ghana-independence-bill; Lumumba, 30 June 1960 [O] https://www.marxists.org/subject/africa/lumumba/1960/06/independence.htm (two sentences, beside King Baudouin's speech, to find). Resolution 169 on Katanga [O].
5. Photographs: "PatriceLumumba1960.jpg"; "KAR Mau Mau.jpg" [C]; independence in Accra (to find).
6. Defines: *settler colony, self-government, secession, trusteeship, unilateral declaration of independence*. Recalls Book 7 ch. 25. Leaves rule after independence to 21, South Africa and Namibia to 23, Angola's war as a Cold War front to 2.
7. **Contested**: deaths in Algeria and Kenya; whether empires left because they were pushed, or because they no longer paid. Read: Elstein [O] https://historyreclaimed.co.uk/how-kenyan-history-is-being-rewritten/ (a critic, sharp in tone) against Elkins; Blacker (abstract; its repository is closed to us); Horne and Pervillé on Algeria; Gann and Duignan (Hoover, conservative).

## 21. Independent African states (`21-independent-african-states`)

1. (a) *What was inherited*: borders and the OAU rule of 1964, few graduates, chiefs, armies, one-crop revenues. (b) *One party, one man, or the army*: Ghana, Guinea, Tanzania, Kenya, Zaire; Senegal and Botswana as states with rival parties; number of coups. (c) *Nigeria and Biafra 1966–1970*: two coups, killings of Igbos in the north,
   secession, oil, blockade, relief flights, reintegration. (d) *Ethiopia*: Haile Selassie, 1974, Derg, Red Terror, Ogaden, Eritrea, famine 1983–85, resettlement, May 1991. (e) *Uganda, Rwanda, Burundi*: Amin, the Asians' expulsion, Obote, Museveni 1986; Rwanda 1959–64 and 1973, Burundi 1972, RPF invasion of October 1990.
2. Map: Africa 1976 (`Map(-20,53,-36,38)`), states ruled by armies, by one party, by rival parties in one year (own table, cited); Biafra hatched (not in the data). Timeline: time bars of rulers in five states.
3. Charts: successful coups by five-year period 1956–1990 (a published count to find and cite); estimates of famine deaths (cited).
4. Read closely: Arusha Declaration 1967 [O] https://www.marxists.org/subject/africa/nyerere/1967/arusha-declaration.htm (copyright: two sentences). Set: CIA memorandum on Biafra, 1969 [O] https://history.state.gov/historicaldocuments/frus1969-76ve05p1/d27; de Waal, *Evil Days* [O]
   https://archive.org/stream/bub_gb_RcVFXUwraxsC/bub_gb_RcVFXUwraxsC_djvu.txt (short quotations; scanned text has misread words); Human Rights Watch on Rwanda before 1990 [O] https://www.hrw.org/reports/1999/rwanda/Geno1-3-09.htm; the OAU's border resolution (the African Union's site is closed to us: other edition to find).
5. Photographs: "Lockheed L-1049G Super Constellation, Biafra - Government AN0417398.jpg" [C] (relief or arms: check); Haile Selassie or an OAU meeting of 1963.
6. Defines: *one-party state, coup d'état, territorial integrity, blockade, forced resettlement, patronage*. Recalls 20. Leaves farm prices, Ujamaa villages' output and debt to 22, Somalia and Angola as fronts to 2.
7. **Contested**: deaths in Biafra, Ethiopia, Uganda, Burundi; how much rests on colonial rule and how much on later choices. Read: Ayittey or Bauer (classical liberal, African rulers' choices) and Mamdani or Cooper (colonial forms of rule); Jackson and Rosberg on personal rule.

## 22. Africa's economies, 1960–1991 (`22-africas-economies-1960-1991`)

1. (a) *A good start*: growth to 1973, ports, roads, schools, Volta dam. (b) *Who paid the farmer?*: marketing boards, Ghana's cocoa, Côte d'Ivoire's planters, Ujamaa villages, overvalued money, smuggling. (c) *Mines and oil*: Zambia and Zaire's copper, Nigeria's oil, Botswana's diamonds and what it did with them. (d) *Debt and adjustment*: loans of the 1970s,
   prices fall, interest rises, IMF and World Bank conditions, Ghana from 1983. (e) *Longer lives, more schooling*: vaccines, child deaths, enrolment and its fall, AIDS. Droughts of 1968–74 and 1983–85.
2. Map: Africa 1980 (`Map(-20,53,-36,38)`): crops and mines by place, railways as routes, six countries coloured. Timeline: chronology 1956–1991.
3. Charts: GDP per person 1960–1991, Botswana, Côte d'Ivoire, Ghana, Zambia, Zaire, Kenya (Maddison: Botswana 564 to 5,616, Zaire 1,192 to 738); child deaths 1960–1990 (WDI: Botswana 168 to 52, Ghana 209 to 128); debt as % of national income 1970–1990 (WDI: Côte d'Ivoire 26 to 187).
4. Read closely: World Bank, *Accelerated Development*, 1981 (Berg report), the pages on Ghana's cocoa [O] https://documents1.worldbank.org/curated/en/702471468768312009/pdf/multi-page.pdf (copyright: two sentences: farmers' price up 6 times while consumer prices rose 22 times, 1963–1979). Set: Nkrumah, *Neo-Colonialism*, introduction [O]
   https://www.marxists.org/subject/africa/nkrumah/neo-colonialism/introduction.htm (two sentences); Lagos Plan of 1980 (to find on an open site); a table of GDP and enrolment (WDI); Ghana's cocoa in the Commons debate of 1956 [O].
5. Photographs: "Akosombo Dam.jpg", "Orapa Diamond Mine, Botswana (ASTER).jpg" (NASA) [C]. Generated scene possible: weighing cocoa at a buying post, southern Ghana, 1960s.
6. Defines: *marketing board, overvalued currency, terms of trade, structural adjustment, debt service*. Recalls cash crops (Book 7 ch. 25). Leaves debt in Latin America to 25, health programmes to 33, population to 34.
7. **Contested**: policies, world prices, geography or colonial inheritance as causes of decline after 1973; effects of adjustment. Read: Bates or Bauer, Berg [O]; Mkandawire and Soludo, or the Lagos Plan; on Botswana, Acemoglu, Johnson and Robinson (publisher's page; cepr.org is closed) and a critic. Say that national accounts are weak (Jerven).

## 23. South Africa under apartheid (`23-south-africa-apartheid`)

1. (a) *Before 1948 and the election*: land acts, colour bar, National Party's win with fewer votes. (b) *The laws*: population register, areas, passes, schools, marriage, homelands; who enforced them, number of prosecutions. (c) *Gold, labour and wages*: mines, migrant workers, manufacturing, white unions and employers, foreign capital, growth and its slowing after 1974.
   (d) *Resistance and repression*: Freedom Charter, Sharpeville, armed wing, Rivonia, Biko, Soweto, unions, township revolt, killings by police, by the ANC's fighters and between Inkatha and the UDF. (e) *War beyond the border, sanctions, talks*: Namibia, Angola, arms and trade sanctions, nuclear bombs built and dismantled, 2 February 1990, laws repealed in 1991. Stop in December 1991 (CODESA opens).
2. Map: southern Africa 1976 (`Map(10,41,-35.5,-7)`), Namibia hatched, homelands as own hatched areas from a cited map. Timeline: chronology 1948–1991.
3. Charts: deaths in political violence 1984–1989 (TRC, vol. 2, table [O]: 175, 922, 1,352, 706, 1,149, 1,403); GDP per person 1950–1991 with Botswana and Brazil (Maddison: 4,041 in 1950, 6,998 in 1980, 6,035 in 1991).
4. Read closely: Population Registration Act 1950, definitions and appeals [O] https://en.wikisource.org/wiki/Population_Registration_Act,_1950 (law text, no copyright). Set: Freedom Charter 1955 [O] https://www.sahistory.org.za/article/freedom-charter-1955; Mandela's statement of 1964 [O]
   https://www.un.org/en/events/mandeladay/court_statement_1964.shtml (two sentences); Verwoerd or a government white paper defending separate development (to find); de Klerk, 2 February 1990 (first site closed to us, to find); TRC table [O] https://www.justice.gov.za/trc/report/finalreport/Volume%202.pdf.
5. Photographs: "DurbanSign1989.jpg" (beach sign), "Apartheid-signs-trainstation.jpg" [C]. A pass book.
6. Defines: *apartheid, pass law, homeland (Bantustan), job reservation, influx control, sanctions*. Recalls the Union and mines (Books 6, 7). Leaves Rhodesia and the Portuguese wars to 20.
7. **Contested**: whether business gained or lost from apartheid; what ended it (sanctions, cost, revolt, the end of Soviet support, demography); who killed whom in 1985–1991. Read: Hazlett after Hutt [O] https://www.econlib.org/library/Enc/Apartheid.html; Lowenberg and Kaempfer (review at cambridge.org); Lipton; Wolpe or a review of the marxist school.

## 24. Latin America: coups, revolution and elections (`24-latin-america-coups-revolution`)

1. (a) *Elected and unelected governments, 1945–1959*: Perón, Vargas, Guatemala 1954, Venezuela's pact of 1958. (b) *Cuba*: Batista, war in the hills and in the towns, 1959, trials and executions, expropriation, Bay of Pigs, one party, emigrants, literacy and health with their level before 1959. (c) *Guerrillas and generals*: Brazil 1964, Che in Bolivia, Uruguay, doctrine of
   national security. (d) *Chile 1970–1990 and Argentina 1973–1983*: Allende's programme, strikes, courts and Congress, American money, 11 September 1973, DINA; ERP and Montoneros, the junta, the disappeared, Falklands. (e) *Central America*: Nicaragua, El Salvador, Guatemala; both sides' killings, outside arms. (f) *Return to elections*: 1978 to 1990, with one-party Mexico and Cuba apart.
2. Map: Latin America 1977 (`Map(-118,-33,-56,33)`), governments of armies, of one party, elected; polities checked for 1980. Timeline: time bars of army rule in eight countries.
3. Charts: number of elected governments among twenty republics by year (own count from a cited table); victims registered by official commissions (cited, with the period and definition of each).
4. Read closely: resolution of Chile's Chamber of Deputies, 22 August 1973 [O] record of the sitting https://www.bcn.cl/laborparlamentaria/documento?id=579102, English https://www.economiaysociedad.cl/chamber-of-deputies-resolution, beside Allende's reply of 24 August [O] https://www.marxists.org/espanol/allende/1973/agosto24.htm (our translation, two sentences).
   Set: notes of 15 September 1970, "make the economy scream" [O] https://history.state.gov/historicaldocuments/frus1969-76v21/d93; Castro 1953 [O] https://www.marxists.org/history/cuba/archive/castro/1953/10/16.htm (two sentences); Guatemala's commission [O] https://hrdag.org/wp-content/uploads/2013/01/CEHreport-english.pdf; Commons, 15 June 1982 [O].
5. Photographs: "Fidel Castro - MATS Terminal Washington 1959.jpg" [C]; the Mothers in the Plaza de Mayo and La Moneda in September 1973 (to find; both category names tried are empty).
6. Defines: *junta, disappeared person, expropriation, amnesty law*. Recalls populism (Book 7 ch. 27) and guerrilla war (ch. 10). Leaves the missile crisis to 2, prices and Chile's economic policy to 25, liberation theology to 39.
7. **Contested**: Chile 1973; numbers in Argentina and Cuba; outside powers' share; Guatemala. Read: Falcoff, *Modern Chile* (conservative; commentary.org is closed to us: a review) and Kornbluh or Winn; the Chilean dossier [O] https://www.economiaysociedad.cl/1973-how-chile-was-saved (written by a side); Stoll on Guatemala beside the commission.

## 25. Latin America's economies (`25-latin-americas-economies`)

1. (a) *Making at home what was imported*: Prebisch, tariffs, state steel and oil, cars; what grew and what it cost exporters and farmers. (b) *Brazil*: Kubitschek, Brasília, growth above 10 % a year in 1970–1973, dams, frontier, foreign loans. (c) *Prices*: how deficits became inflation, indexation, Bolivia 1985, Argentina 1989, failed freezes, stabilisation. (d) *Debt*: petrodollars, interest rates,
   Mexico in August 1982, the lost decade, Brady plan. (e) *Chile*: 1970–1973 in figures, shock of 1975, tariffs to 10 %, collapse of 1982–83, recovery, pensions; Colombia as the steady case; Cuba's sugar and Soviet prices in a paragraph. Mexico and Argentina open up by 1991.
2. Map: South America 1980 (`Map(-82,-34,-56,13)`): steel, car plants, Brasília, Itaipu, copper, oil; roads as routes. Timeline: chronology 1947–1991.
3. Charts: GDP per person 1945–1991, Argentina, Brazil, Chile, Mexico, Venezuela (Maddison); yearly inflation 1983–1991, Argentina, Bolivia, Brazil (Dallas Fed 1993, table 1 [O] https://www.dallasfed.org/~/media/documents/research/er/1993/er9304c.pdf, logarithmic axis: Bolivia 8,175 % in 1985, where WDI gives 11,750 %, a yearly mean); debt as % of income (WDI: Mexico 50 in 1982, 78 in 1987).
4. Read closely: Prebisch, *The Economic Development of Latin America and its Principal Problems*, 1950 (UN document; the commission's site is closed to us: edition to find on un.org or archive.org). Set: the inflation table [O]; Chile's accounts 1970–1990 (WDI growth: 1972 −0.7, 1975 −12.3, 1982 −11.5 %); Kubitschek's plan or a Brazilian law; a letter of
   intent or FRUS paper on Mexico 1982 (to find).
5. Photographs: "Construção de Brasília 1959-35.jpg" (Brazilian National Archives) [C]; a banknote of a hyperinflation.
6. Defines: *import substitution, indexation, hyperinflation (50 % a month), default, primary surplus or stabilisation plan*. Recalls tariffs (Book 7 ch. 10–11), terms of trade (ch. 22). Leaves politics to 24, world money to 26, privatisation in Europe to 31.
7. **Contested**: did import substitution fail or was it stopped by the debt shock; Chile's results and to whom they are owed; origin of inflation (deficits or supply). Read: Harberger or Edwards (liberal), Ffrench-Davis (critic); Prebisch against Haberler or Viner; Taylor on Argentina's closed economy.

## Boundaries with the other chapters, as proposed for the sync

| Subject | Told in | The others |
|---|---|---|
| Suez 1956, war of 1967, war of October 1973 | 15 | 2 only the superpowers; 16 only the oil |
| Oil price, embargo, OPEC's own reasons | 16 | 31 the effect on prices and jobs, 26 on currencies and petrodollars, 25 and 22 on debt; one price table for all |
| Iran 1951–53, Iran–Iraq war | 17 | 16 one sentence each; 16 owns Kuwait 1990–91 |
| Cuba 1959, Bay of Pigs, Cuban society | 24 | 2 owns October 1962 and recalls the rest; Cuba's economy: a paragraph in 25 |
| Angola, Mozambique | 20 to independence in 1975 | 2 the Cold War front, 23 South Africa's part |
| Ethiopia's revolution, famine and war | 21 | 2 one line |
| End of slavery in Saudi Arabia, Mauritania; Portuguese forced labour | 12 | 16, 20 one sentence |
| Kenya's detention camps and their work | 20 | 12 may cite them |
| Emergency of 1975–77 in India | 14 | 34 owns the sterilisations |
| Singapore and Malaysia's growth | 19 | 30 compares, and owns the dispute over the state's role |
| Chile: politics / economy | 24 / 25 | 26 and 31 a line each |
| Structural adjustment, terms of trade | defined in 22 | 25, 26 recall them |
| Liberation theology; revival of religion | 39 | 17 keeps political Islam and Iran, 24 a sentence |
| Gulf states' slaves, foreign workers | 12 / 16 | |

Nobody has, by the outline: Nasser's Egypt and Ba'athist Syria and Iraq as states (a section in 15 and one in 16 at most), Turkey, Sri Lanka, the independence of the Caribbean, Morocco, Tunisia and Libya (a paragraph in 20).
