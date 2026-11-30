---
url: https://arxiv.org/abs/2611.29380v1
published: 2026-11-22T10:46:51+00:00
source: arxiv
domain: math
license: CC-BY-4.0
---

# On the number theory of the Greeks. I. The Fundamental Theorem of Arithmetic

In diesem Artikel stellen wir Euklids Fundamentalsatz der Zahlentheorie vor und bringen Belege für die Behauptung, dass dieser heute weitgehend unbekannte Satz den Zahlentheoretikern vor Gauß so vertraut war wie uns die Gaußsche Version des Fundamentalsatzes.

In einem zweiten Teil werden wir die Bedeutung von Euklids Fundamentalsatz für die heutige Algebra erläutern. Dabei gehen wir von Ringen aus, in denen das Gaußsche Lemma gilt, und stoßen so auf Begriffe wie den der ganzen Abgeschlossenheit und auf Dedekinds Prager Satz.

Der Fundamentalsatz der Arithmetik, die Eindeutigkeit der Primfaktorzerlegung in den natürlichen Zahlen $\mathbb{N}$, wurde erstmals von Gauß in seinen Disquisitiones Arithmeticae [14] explizit formuliert und bewiesen. Bisweilen liest man, dieser Satz gehe auf Euklid zurück. Ganz falsch ist das sicher nicht, besser allerdings wäre es, die Frage etwas anders zu stellen: es geht ja in erster Linie nicht darum, ob Euklid wusste, dass sich jede Zahl eindeutig in ihre Primfaktoren zerlegen lässt: den meisten Autoren, die sich z.B. mit der Konstruktion vollkommener und befreundeter Zahlen befassten, waren zumindest Spezialfälle dieses Resultats geläufig, und manche (nach Euklid insbesondere al-Farisi, sh. [1], und Prestet, sh. [15]) gaben dafür auch Beweise à la Euklid. Aber erst Gauß machte die eindeutige Primzerlegung zu einem Fundamentalsatz.

Interessant ist daher vielmehr, ob Euklid dieses Ergebnis so verstanden hat wie wir, d.h. ob er dessen fundamentalen Charakter erkannt hat. Letzteres war nun zweifellos nicht der Fall. Dies wirft dann die Frage auf, was denn die Grundlage der Euklidischen Zahlentheorie war, und die Antwort darauf wird meist durch den Hinweis auf den fundamentalen Charakter des euklidischen Algorithmus erledigt. Die Hauptergebnisse der euklidischen Zahlentheorie, insbesondere das Euklidische Lemma, wonach irreduzible Elemente prim sind, werden bei Euklid aber alle mit Hilfe der Proposition VII.19 bewiesen. Wir wollen im Folgenden zeigen, dass diese nur wenig bekannte Proposition nicht nur für Euklid fundamental war, sondern von Euler und anderen Zahlentheoretikern als “Ersatz” für die eindeutige Primzerlegung benutzt wurde und selbst heute noch, wenn auch unter anderem Namen, eine gewisse Rolle in der modernen Algebra spielt.

## 1. Eindeutige Primzerlegung?

Wenn man liest, dass Euklid die eindeutige Primzerlegung gekannt und bewiesen habe, bezieht sich diese Aussage auf Euklids (vgl. die Euklidausgaben von Thaer [30] und Heath [16]):

> *Proposition IX.14. Ist eine Zahl die kleinste, welche von gegebenen Primzahlen geteilt wird, dann wird sie von keinen anderen Primzahlen geteilt außer den ursprünglichen.*

Mit anderen Worten: ist $n=\operatorname{kgV}(p_{1},\ldots,p_{t})$ das kleinste gemeinsame Vielfache der $p_{j}$, so sind $p_{1}$, …, $p_{t}$ die einzigen Primfaktoren von $n$. Anscheinend war es Heath [16, vol. II, p. 402], der darin die eindeutige Primzerlegung gesehen hat: in seinen Kommentaren zu IX.14 schreibt er:

> *In other words, a number can be resolved into prime factors in only one way.*

Dass Euklid nicht das Produkt, sondern die kleinste durch $p_{1}$, …, $p_{t}$ teilbare Zahl benutzt, liegt daran, dass Euklids geometrische Sprache ihm nur erlaubt hat, von Produkten von zwei (ebene Zahlen) oder drei Zahlen (solide Zahlen) zu sprechen.

Dass er den Beweis exemplarisch an einer Zahl, die durch drei verschiedene Primzahlen teilbar ist, durchführt, entspricht den Gepflogenheiten in der griechischen Mathematik und ist eine Konsequenz der Tatsache, dass den Griechen die Technik der vollständigen Induktion fehlte.

Die wesentliche Schwäche von IX.14 im Vergleich zum Satz von der eindeutigen Primzerlegung ist die Tatsache, dass IX.14 die eindeutige Primzerlegung nur für Produkte verschiedener Primzahlen liefert, also für quadratfreie Zahlen; letztendlich besagt IX.14 von einem Produkt $n=p_{1}^{a_{1}}p_{2}^{a_{2}}p_{3}^{a_{3}}$ nur, dass $p_{1}$, $p_{2}$ und $p_{3}$ die einzigen Primfaktoren von $n$ sind.

Trotz dieses Mangels wird Euklids IX.14 ebenso wie heute der Satz von der Eindeutigkeit der Primzerlegung mit “Euklids Lemma” (Prop. VII.30) bewiesen, wonach aus $p\mid ab$ für prime $p$ immer $p\mid a$ oder $p\mid b$ folgt. Was Euklid also von einer vollständigen Formulierung nebst Beweis des Fundamentalsatzes der Arithmetik abgehalten hat, war zum einen sicherlich die mangelhafte Sprache, derer er sich bedienen musste, zum andern aber auch die Tatsache, dass IX.14 für Euklid alles andere als fundamental war und nicht viel mehr als ein kleines Lemma, das er beiläufig erwähnt. Euklid benutzt seine Proposition IX.14 in der Folge an keiner Stelle, und diese Beobachtung allein verbietet es, in diesem Zusammenhang von einem Fundamentalsatz zu sprechen.

Das Fundament der euklidischen Zahlentheorie ist die Existenz des euklidischen Algorithmus, und der Fundamentalsatz, aus dem die zentralen Sätze gewonnen werden, ist Euklids Proposition VII.19, welcher wir uns nun zuwenden wollen.

## 2. Euklids Proposition VII.19

Um Euklids Proposition VII.19 verstehen zu können, benötigen wir seine Definition VII.20:

> *Zahlen sind proportional, wenn die erste Zahl dasselbe Vielfache, oder derselbe Teil, oder dieselben Teile, der zweiten ist wie die dritte der vierten.*

Dass die erste Zahl dasselbe Vielfache der zweiten ist wie die dritte der vierten, bedeutet, dass es eine natürliche Zahl $m$ gibt mit $a=mb$ und $c=md$. Entsprechend bedeutet “derselbe Teil”, dass es einen Teiler $n$ von $b$ und $d$ gibt mit $a=\frac{1}{n}b$ und $c=\frac{1}{n}d$; mit $b=nx$ und $d=ny$ liefert dies $a=x$, $b=nx$, $c=y$, $d=ny$. Endlich bedeutet “dieselben Teile” $a=\frac{m}{n}b$ und $c=\frac{m}{n}d$ für natürliche Zahlen $m,n$ mit $n\mid b$ und $n\mid d$. Übersetzt bedeutet dies also:

Definition. Für natürliche Zahlen $a,b,c,d\in\mathbb{N}$ sind die Verhältnisse $a:b$ und $c:d$ proportional (d.h. es gilt $a:b=c:d$) genau dann, wenn es $m,n,x,y\in\mathbb{N}$ gibt mit

$$a=mx,\quad b=nx,\quad c=my,\quad d=ny.$$

So ist z.B. $6:2=9:3$ via $m=3$, $n=1$, $x=2$ und $y=3$. Damit lautet

> *Proposition VII.19. Sind vier Zahlen proportional, dann ist das Produkt der ersten und der vierten gleich dem Produkt der zweiten und der dritten Zahl. Ist das Produkt der ersten und der vierten gleich dem Produkt der zweiten und der dritten Zahl, dann sind die vier Zahlen proportional.*

Euklid behauptet also, dass genau dann $a:b=c:d$ ist, wenn $ad=bc$ gilt. In der darauf folgenden Proposition VII.20 zeigt Euklid, dass die minimalen Zahlen $a,b$ mit Verhältnis $c:d$ diese Zahlen $c$ und $d$ teilen, und zwar so, dass $c=am$ und $d=bm$ gilt. In VII.21 und VII.22 schließlich wird gezeigt, dass $a$ und $b$ genau dann die minimalen Zahlen mit $a:b=c:d$ sind, wenn $a$ und $b$ teilerfremd sind.

Wir neigen dazu, Euklids Proportionen von Zahlen mit den modernen Brüchen zu identifizieren (für Euklid waren Proportionen keine Zahlen, und er erklärt auch nicht, wie man Proportionen addiert); in dieser Sprache geht es in den Propositionen VII.19 ff. darum zu zeigen, dass sich jeder Bruch eindeutig in maximal gekürzter Form darstellen lässt.

### Von Zahlen und Größen

Neben Proportionen von Zahlen behandelt Euklid in Buch V auch Proportionen von Größen; darunter fallen Winkel, Längen, Flächen und Volumina, also Objekte, die sich kontinuierlich ändern können. Alle gleichartigen Größen bei Euklid haben folgende Eigenschaften: man kann sie addieren, und sie verhalten sich archimedisch in folgendem Sinne: sind $A$ und $B$ Größen derselben Art (solche lassen sich in Bezug auf ihre Größe vergleichen), so gibt es immer ein $n\in\mathbb{N}$ derart, dass $nB>A$ ist.

Für Verhältnisse $A:B$ und $C:D$ von Größen gilt nach einer Eudoxos zugeschriebenen Definition (Def. V.5) $A:B=C:D$ genau dann, wenn gilt: für alle natürlichen Zahlen $m,n$ ist $mA<nB$ ($mA=nB$; $mA>nB$) genau dann, wenn $mC<nD$ ($mC=nD$; $mC>nD$) ist.

Damit lässt sich dann z.B. zeigen, dass sich Kreisen einbeschriebene ähnliche Polygone zueinander verhalten wie die Quadrate über den Kreisdurchmessern (Prop. XII.1), oder dass sich Kreise zueinander verhalten wie die Quadrate über ihren Durchmessern (Prop. XII.2).

Um die Unterschiede der Definition der Proportionalität von Zahlen und Größen deutlich zu machen, stellen wir Folgendes fest:

- Euklids Definition der Proportionalität von Zahlen ist nicht nur in $\mathbb{N}$, sondern in beliebigen multiplikativ geschriebenen Monoiden sinnvoll.

- Die Definition der Proportionalität von Größen ist für alle additiv geschriebenen und im obigen Sinne “archimedischen” Monoide sinnvoll.

Prinzipiell ließen sich Zahlen auch als Größen auffassen; Euklid macht das aber nicht. Die manchmal anzutreffende Behauptung, Euklid habe Aussagen über Proportionen von Größen bewusst oder unbewusst auf Zahlen angewandt, scheint mir weitgehend unbegründet zu sein und passt auch nicht recht zur Tatsache, dass die Lehre der Proportionen von Zahlen deutlich älter ist als diejenige von Größen.

## 3. Folgerungen aus Euklids VII.19

Euklids VII.19 ist ein auf den ersten Blick unscheinbares Resultat; tatsächlich handelt es sich dabei aber um ein ganz außerordentliches Ergebnis. Im Folgenden wollen wir kurz auf einige bekannte Folgerungen aus VII.19 eingehen. Den Anfang macht

###### Proposition 1.

Aus VII.19 folgt Euklids Lemma: alle irreduziblen Elemente sind prim.

###### Beweis.

Sei $p$ irreduzibel und $p\mid bc$, also $pd=bc$. Nach VII.19 gibt es $m,n,x,y$ mit $p=mx$, $b=nx$, $c=my$ und $d=ny$. Da $p$ irreduzibel ist, ist $m$ oder $x$ eine Einheit, und dies impliziert $p\mid b$ im ersten und $p\mid c$ im zweiten Fall. ∎

VII.19 genügt auch zum Beweis der folgenden Verallgemeinerung von Euklids Lemma:

###### Proposition 2.

Euklids Proposition VII.19 für natürliche Zahlen ist äquivalent mit dem folgenden Resultat: ist $a\mid bc$ und $\operatorname{ggT}(a,b)=1$, dann gilt $a\mid c$.

###### Beweis.

Es gelte VII.19. Ist dann $a\mid bc$, also $ad=bc$ für ein $d\in\mathbb{N}$, so gibt es $m,n,x,y\in\mathbb{N}$ mit $a=mx$, $b=nx$, $c=my$ und $d=ny$. Wegen $\operatorname{ggT}(a,b)=1$ muss daher $x=1$ sein, folglich ist $a=m$ ein Teiler von $c=my$.

Sei nun $ad=bc$, und setze $x=\operatorname{ggT}(a,b)$. Dann gibt es $m,n\in\mathbb{N}$ mit $a=mx$ und $b=nx$. Daher ist $md=nc$ und $\operatorname{ggT}(m,n)=1$; dies impliziert $m\mid c$, also $c=my$ für ein $y\in\mathbb{N}$. Damit ist aber $d=\frac{nc}{m}=ny$, d.h. es gilt (1). ∎

Es ist heutzutage natürlich kein Problem, die Eindeutigkeit der Primfaktorzerlegung mit Hilfe von Prop. 2 (oder dem Euklidschen Lemma) zu beweisen. Unter Zuhilfenahme einer Idee von Zermelo [33] kann man das aber direkt aus Euklids VII.19 herleiten:

###### Proposition 3.

Die Eindeutigkeit der Zerlegung in irreduzible Elemente folgt aus Euklids VII.19.

###### Beweis.

Wäre die Eindeutigkeit falsch, so gäbe es eine kleinste natürliche Zahl $N$ mit zwei verschiedenen Faktorisierungen. Sei $p$ ein irreduzibler Faktor der ersten Faktorisierung, und schreibe $N=ph$; entsprechend sei $q$ ein irreduzibler Faktor der zweiten Faktorisierung, und $N=qk$. Aus $ph=qk$ folgt mit VII.19 die Existenz von $m,n,x,y\in\mathbb{N}$ mit $p=mx$, $q=nx$, $k=my$ und $h=ny$. Da $p$ irreduzibel ist, muss $m=1$ oder $x=1$ sein. Dann folgt aber $p\mid q$ (und damit $p=q$) im ersten und $p\mid k$ im zweiten Fall. Im zweiten Fall ist $k<N$, nach Wahl von $N$ besitzt $k$ also eine eindeutige Zerlegung in irreduzible Elemente; wegen $p\mid k$ kommt $p$ in dieser vor, also auch in derjenigen Zerlegung von $k$, die aus der zweiten Faktorisierung von $N$ durch Weglassen von $q$ entsteht. In beiden Fällen kommt $p$ also auch in der zweiten Faktorisierung vor, und Kürzen von $p$ liefert eine natürliche Zahl $M=\frac{N}{p}<N$ mit zwei verschiedenen Faktorisierungen in irreduzible Elemente: dieser Widerspruch zur Annahme der Minimalität von $N$ beweist den Satz. ∎

Kalmár [19] (vgl. Surányi [27, 28]) nennt Euklids VII.19 den Vierzahlensatz und schreibt ihn Euler zu. Die Verallgemeinerung auf mehr Zahlen (ausgehend von einer Faktorisierung $a_{1}\cdots a_{i}=b_{1}\cdots b_{j}$) hat Euler ebenfalls schon gekannt; sie folgt durch Induktion über die Anzahl der Faktoren aus dem einfachen Vierzahlensatz. Kalmár hat dann bemerkt, dass aus dieser Verallgemeinerung die Eindeutigkeit der Primzerlegung folgt (sh. auch Bell [4, 5], Rosenthall [26] und Erdős & Surányi [9]), und Surányi [28, S. 44 ff.] gab für den Vierzahlensatz einen geometrischen Beweis. Es scheint bisher niemandem aufgefallen zu sein, dass der Vierzahlensatz euklidischen Ursprungs ist.

Es ist eine leichte Übung, z.B. mit Hilfe des Satzes von der eindeutigen Primzerlegung das folgende Resultat zu beweisen, das in vielen elementaren Untersuchungen über diophantische Gleichungen benutzt wird:

###### Proposition 4.

Sind $a,b\in\mathbb{N}$ teilerfremd und ist $ab$ ein Quadrat, so sind auch $a$ und $b$ Quadrate.

Auch diese Proposition ist eine einfache Folgerung aus dem Euklidischen VII.19, wie man leicht nachrechnet (wir werden auf den Beweis in Prop. 9 noch einmal zurückkommen). Gauß hat in den Disquisitiones [14] als erster darauf hingewiesen, dass dieses Ergebnis (bzw. die Verallgemeinerung auf $n$-te Potenzen) aus der eindeutigen Primzerlegung in $\mathbb{Z}$ folgt. Der Umkehrschluss, dass sich Prop. 4 nur mit Hilfe des Fundamentalsatzes der Arithmetik beweisen lässt, ist oft anzutreffen, aber falsch.

Euler, dem ja oft nachgesagt wird, er hätte die eindeutige Primzerlegung in seinen Arbeiten unbewusst benutzt oder als selbstverständlich angesehen, hat Prop. 4 in seiner ersten Arbeit [10] über diophantische Fragen erwähnt:

> *Factum ex duobus pluribusque numeris inter se primis nec quadratum nec cubus nec ulla alia potestas esse potest, nisi singuli factores sint quadrata vel cubi vel eiusmodi aliae potestates.*

Anstatt einen Beweis zu geben, bemerkt er dann:

> *Demonstratio huius Lemmatis facilis est atque ab Euclide iam est tradita, ita ut superfluum foret eam hic exponere.*

Es ist mir nicht bekannt, auf welches Ergebnis von Euklid sich Euler hier bezieht. Für Quadrate folgt die Behauptung relativ einfach aus Euklids Theorie der ähnlichen ebenen Zahlen (ähnliche ebene Zahlen sind in heutiger Sprechweise Zahlen, deren Produkt ein Quadrat ist; vgl. IX.1 und IX.2), und für höhere Potenzen mit etwas mehr Mühe aus vielen seiner Propositionen im Buch VIII.

Wo wir uns also auf die eindeutige Primzerlegung, d.h. eine einführende Vorlesung in die Zahlentheorie oder die Gaußschen Disquisitiones [14], berufen würden, erledigt Euler das mit einem Verweis auf Euklid. Es scheint mir recht plausibel, dass Euler auch an anderen Stellen, an denen wir eine Lücke sehen, die durch eindeutige Primzerlegung geschlossen werden kann, etwaige Einwände mit einem Hinweis auf Euklid abgetan hätte.

In [11] zum Beispiel führt er zum Studium befreundeter Zahlen die Summe $\sigma(n)$ aller Teiler von $n\in\mathbb{N}$ ein und zeigt in Lemma 1, dass $\sigma$ multiplikativ ist, also $\sigma(mn)=\sigma(m)\sigma(n)$ für teilerfremde Zahlen $m,n$ gilt. Hier ist sein Beweis: “Denn das Produkt $mn$ hat erstens die einzelnen Teiler beider Faktoren $m$ und $n$, und ist dann noch teilbar durch die Produkte der Teiler von $m$ und derjenigen von $n$. Deshalb ist die Summe aller Teiler von $mn$ gleich dem Produkt von $\sigma(m)$ und $\sigma(n)$.” Euler benutzt also das folgende Lemma ohne Beweis:

###### Lemma 5.

Seien $m$ und $n$ teilerfremd. Dann lässt sich jeder Teiler $a$ von $mn$ eindeutig in der Form $a=rs$ schreiben, wo $r\mid m$ und $s\mid n$ gilt.

Wir würden dieses Lemma heute ohne zu zögern aus dem Fundamentalsatz der Arithmetik herleiten; Euler hätte dagegen vermutlich auf Euklid verwiesen: Die Existenz von $r$ und $s$ folgt so: $a\mid mn$ bedeutet $ab=mn$ für ein $b\in\mathbb{N}$; Euklids VII.19 liefert die Existenz von $r,s,t,u\in\mathbb{N}$ mit $a=rs$, $b=tu$, $m=rt$ und $n=su$, und die Behauptung folgt. Die Eindeutigkeit ist aber klar: ist $a=rs=r^{\prime}s^{\prime}$ mit $r,r^{\prime}\mid m$ und $s,s^{\prime}\mid n$, so ist $r\mid r^{\prime}s^{\prime}$ und $\operatorname{ggT}(r,s^{\prime})\mid\operatorname{ggT}(m,n)=1$, nach Prop. 2 also $r\mid r^{\prime}$. Ebenso folgt $r^{\prime}\mid r$, also $r=r^{\prime}$ und $s=s^{\prime}$.

## 4. Die Lücke

Die Gültigkeit von Euklids VII.19 ist, wie wir gesehen haben, für die Eindeutigkeit der Zerlegung in irreduzible Elemente in $\mathbb{N}$ verantwortlich. Eine einfache Struktur, in welcher VII.19 nicht mehr richtig ist, ist das Monoid $M=\{1,5,9,13,\ldots\}$ aller natürlichen Zahlen $\equiv 1\bmod 4$ (Hilbert hat in seiner Vorlesung [18] das Monoid aller natürlichen Zahlen $\equiv 1\bmod 5$ benutzt, um die Einführung von Idealen zu motivieren). In $M$ gilt offenbar $21\cdot 21=9\cdot 49$ (diese Gleichung zeigt auch sofort, dass das Analogon von Prop. 4 in $M$ nicht gilt), aber $49:21\neq 21:9$; denn aus (1) folgt die Existenz von $m,n,x,y\in M$ mit $49=mx$, $21=nx=my$ und $9=ny$. Da $9$ in $M$ irreduzibel ist, muss $n=1$ oder $y=1$ sein. Im ersten Fall ist $y=9$, also $9\mid my=21$, im zweiten Fall $n=9$ und damit ebenfalls $9\mid nx=21$; beides ist unmöglich.

Dagegen zeigt man leicht, dass für $a,b,f\in M$ immer $a:b=af:bf$ gilt. Also ist

$$49:21=49\cdot 9:21\cdot 9=21\cdot 21:21\cdot 9=21:9,$$

wobei wir zweimal die Beobachtung $a:b=af:bf$ angewendet haben. Wie wir aber schon gesehen haben, ist die Gleichung $49:21=21:9$ falsch. An welcher Stelle haben wir den Fehler gemacht? Die Gleichungen $49:21=21\cdot 21:21\cdot 9$ und $21\cdot 21:21\cdot 9=21:9$ sind, wie man leicht auch direkt nachprüft, zweifellos richtig. Der Fehler in der obigen Argumentation liegt in der Annahme, dass die Gleichheit von Proportionen transitiv ist: aus $a:b=c:d$ und $c:d=e:f$ folgt im Allgemeinen nicht, dass auch $a:b=e:f$ ist.

Taisbak hat in [29] herausgefunden, dass Euklid im Beweis seines Fundamentalsatzes VII.19 genau diese Lücke gelassen hat: er hat die Transitivität der Gleichheit benutzt, aber nicht bewiesen. Wie diese Lücke zu schließen ist, kann man bei Taisbak [29] wie auch bei Pengelley & Richman [22] nachlesen. Das einfache Argument beruht darauf zu zeigen, dass man einige der Zahlen im Vierzahlensatz mehr oder weniger “kanonisch” als größte gemeinsame Teiler wählen kann:

###### Lemma 6.

Sei $a:b=c:d$. Dann gibt es $p,q,r,s\in\mathbb{N}$ mit $a=pr$, $b=qr$, $c=ps$ und $d=qs$, wobei wir $r=\operatorname{ggT}(a,b)$ und $s=\operatorname{ggT}(c,d)$ wählen können.

###### Beweis.

Aus $a:b=c:d$ folgt die Existenz von Zahlen $m,n,x,y\in\mathbb{N}$ mit (1). Also ist $x\mid\operatorname{ggT}(a,b)$ und $y\mid\operatorname{ggT}(c,d)$, folglich gibt es $i,j\in\mathbb{N}$ mit $\operatorname{ggT}(a,b)=ix$ und $\operatorname{ggT}(c,d)=jy$. Aus $ix\mid a=mx$ und $ix\mid b=nx$ erhalten wir $i\mid m$ und $i\mid n$, also $m=pi$ und $n=qi$ mit $p,q\in\mathbb{N}$. Insbesondere ist $a=pix=p\cdot\operatorname{ggT}(a,b)$ und $b=q\cdot\operatorname{ggT}(a,b)$.

Jetzt behaupten wir $i\mid j$. Aus Symmetriegründen (die Situation ist symmetrisch unter Vertauschung von $(a,b,x)$ mit $(c,d,y)$) ist dann auch $j\mid i$, also $i=j$. Aber dann bekommen wir wie gewünscht $c=my=piy=pjy=p\cdot\operatorname{ggT}(c,d)$ und $d=ny=qiy=qjy=q\cdot\operatorname{ggT}(c,d)$.

Es bleibt $i\mid j$ zu zeigen. Aus $m=pi$ und $n=qi$ folgt $iy\mid my=c$ und $iy\mid ny=d$. Also ist $iy\mid\operatorname{ggT}(c,d)=jy$, und damit $i\mid j$ wie behauptet. ∎

Damit können wir die Transitivität der Gleichheit so zeigen: sei $a:b=c:d$ und $c:d=e:f$. Nach Lemma 6 gibt es $p,q\in\mathbb{N}$ mit $a=p\cdot\operatorname{ggT}(a,b)$, $b=q\cdot\operatorname{ggT}(a,b)$, $c=p\cdot\operatorname{ggT}(c,d)$ und $d=q\cdot\operatorname{ggT}(c,d)$. Wenden wir dieses Lemma ein zweites Mal an, so finden wir $p^{\prime},q^{\prime}\in\mathbb{N}$ mit $c=p^{\prime}\cdot\operatorname{ggT}(c,d)$, $d=q^{\prime}\cdot\operatorname{ggT}(c,d)$, $e=p^{\prime}\cdot\operatorname{ggT}(e,f)$ und $f=q^{\prime}\cdot\operatorname{ggT}(e,f)$. Kürzen liefert $p=p^{\prime}$ und $q=q^{\prime}$, und damit ist sicherlich $a:b=e:f$.

Man beachte, dass Lemma 6 in dem oben angeführten Monoid $M$ nicht gilt, da in $M$ zwei Zahlen keinen ggT zu haben brauchen. So sind die gemeinsamen Teiler von $3^{2}\cdot 7\cdot 11$ und $3^{2}\cdot 7\cdot 19$ in $M$ gegeben durch $1$, $3^{2}$ und $3\cdot 7$, aber es gibt keinen größten gemeinsamen Teiler bezüglich der Teilbarkeit, also keinen gemeinsamen Teiler, der durch alle gemeinsamen Teiler teilbar ist.

## 5. Euklid oder Pythagoras?

Zahlreiche Mathematikhistoriker schreiben Euklids Zugang zur Zahlentheorie den Pythagoreern zu. Diese sind, wie man annimmt, auf dem Weg über die Musik zu ihren Proportionen gekommen: sie hatten beobachtet, dass die Längen schwingender Saiten in einfachen Verhältnissen zueinander stehen, wenn die entsprechenden Töne harmonisch klingen. So entsprechen die Verhältnisse $1:2$ bzw. $2:3$ der Oktave bzw. der Quinte.

Eine der ersten Beobachtungen dürfte dann gewesen sein, dass sich gewisse Proportionen vereinfachen lassen: so ist ja $2:4=1:2$. Letztlich führt diese Fragestellung zwangsläufig auf das Ergebnis, dass sich Proportionen eindeutig kürzen lassen: sind $m$ und $n$ minimal mit $a:b=m:n$, so gilt $m\mid a$ und $n\mid b$; genauer: es gibt ein $x\in\mathbb{N}$ mit $a=mx$ und $b=nx$. Das ist aber der Inhalt von Euklids Prop. VII.20. Danach wird in VII.22 gezeigt, dass die minimalen $m$ und $n$ teilerfremd sind.

Hat man VII.20 einmal empirisch entdeckt, und ist $a:b=c:d$, so folgt einerseits $a=mx$ und $b=nx$, andererseits $c=my$ und $d=ny$. Das ist aber gerade die Euklidische Definition der Proportionalität von Zahlen, die sich damit ganz natürlich aus der Beschäftigung mit elementarsten Eigenschaften von Proportionen ergibt.

Nach Meinung von van der Waerden [31] machten die Pythagoreer diesen Vierzahlensatz zur Grundlage ihrer Zahlentheorie, welche Euklid dann später samt Aufbau im Wesentlichen unverändert übernahm. Ebenso wie andere Kommentatoren vor und nach ihm hat van der Waerden Euklids Definition der Proportionalität von Zahlen eher als Fehltritt denn als Geniestreich betrachtet. Allerdings zeigen die obigen Betrachtungen und z.B. der Beweis von Lemma 5, dass die Definition einerseits recht natürlich und andererseits der Vierzahlensatz zum Beweis fundamentaler Ergebnisse der diophantischen Analysis durchaus geeignet ist.

Außer den von van der Waerden angeführten Argumenten für die Behauptung, Euklids Buch VII gehe auf die Pythagoreer zurück, kann man auch das Fehlen des Beweises der Transitivität der Gleichheit für Proportionen von Zahlen als Beleg dafür auffassen: bei Zugrundelegung der von Eudoxos gegebenen Definition der Gleichheit von Proportionen wird der Beweis der Transitivität der Gleichheit fast trivial. Dennoch hat ihn Euklid in V.11 ausgeführt. Dies mag daran liegen, dass die Lehre der Proportionen von Größen auf Eudoxos zurückgeht, und dass zu dessen Zeit die Einsicht, dass derartige Schritte bewiesen werden müssen, unter den Mathematikern bereits verbreitet war. Es ist meiner Ansicht nach durchaus denkbar, dass die Pythagoreer schlicht übersehen haben, dass die Transitivität der Gleichheit von Proportionen von Zahlen überhaupt nicht trivial ist. Dass auch Euklid das nicht gesehen hat, obwohl er natürlich V.11 kannte, verwundert schon eher, ließe sich aber dadurch erklären, dass er die Zahlentheorie der Pythagoreer ohne große Änderungen in sein Buch VII übernommen hat.

## 6. Der Vierzahlensatz

Um uns über die Bedeutung des Euklidischen Vierzahlensatzes Klarheit zu verschaffen, nennen wir Integritätsringe, in denen dieser Satz gilt, Rieszsche Ringe. In einem Rieszschen Ring $R$ folgt also aus $ad=bc$ mit $a,b,c,d\in R$ die Existenz von $m,n,x,y\in R$ mit $a=mx$, $b=nx$, $c=my$ und $d=ny$.

Ein Element $a\in R$ heißt primal, wenn aus $a\mid bc$ für beliebige $b,c\in R$ die Existenz von $r,s\in R$ folgt mit $a=rs$, $r\mid b$ und $s\mid c$. Man beachte, dass $0$ und die Einheiten immer primal sind.

Ein Integritätsring ist offenbar genau dann Rieszsch, wenn jedes Element von $R$ primal ist. Die folgende Proposition zeigt, dass in Rieszschen Ringen alle irreduziblen Elemente prim sind:

###### Proposition 7.

Irreduzible Elemente sind genau dann primal, wenn sie prim sind.

###### Beweis.

Sei $a$ prim und $a\mid cd$; dann ist o.B.d.A. $a\mid c$. Mit $r=a$ und $s=1$ gilt dann $a=rs$, $r\mid c$ und $s\mid d$, d.h. $a$ ist primal.

Sei nun $a$ irreduzibel und primal. Ist $a\mid cd$, so gibt es $r,s$ mit $a=rs$, $r\mid c$ und $s\mid d$. Da $a$ irreduzibel ist, muss $r$ oder $s$ – sagen wir $r$ – eine Einheit sein. Aus $s\mid d$ folgt dann aber $a\mid d$, und damit ist $a$ prim. ∎

Euklid hat in Prop. VII.19 im Wesentlichen gezeigt, dass $\mathbb{Z}$ Rieszsch ist; sein Beweis, dass irreduzible Elemente in $\mathbb{N}$ prim sind, ist im Wesentlichen eine Hälfte des obigen Beweises.

Sieht man sich den Euklidischen Beweis von VII.19 (bzw. dessen Ergänzung durch Taisbak) genauer an, so stellt man fest, dass der Vierzahlensatz in allen GGT-Ringen (dies sind Integritätsringe, in denen je zwei Elemente einen größten gemeinsamen Teiler besitzen) gilt, dass also jeder GGT-Ring Rieszsch ist.

Es sei an dieser Stelle darauf hingewiesen, dass primale Elemente auf der einen und irreduzible bzw. prime Elemente auf der andern Seite von ganz unterschiedlicher Natur sind: so sind Produkte von mehreren irreduziblen (bzw. primen) Elementen nicht mehr irreduzibel (bzw. prim), abgesehen vom trivialen Fall eines einzigen Faktors. Für primale Elemente dagegen gilt:

###### Lemma 8.

Produkte primaler Elemente sind primal.

###### Beweis.

Seien $a,b\in R$ primal; ist $a=0$ oder $b=0$, so ist $ab=0$ primal, wir dürfen also $a,b\neq 0$ annehmen. Sei $ab\mid c_{1}c_{2}$, also $c_{1}c_{2}=abd$. Da $a$ primal ist, gibt es eine Faktorisierung $a=a_{1}a_{2}$ mit $a_{i}\mid c_{i}$. Schreiben wir $c_{i}=a_{i}d_{i}$, so folgt $abd=c_{1}c_{2}=a_{1}a_{2}d_{1}d_{2}=ad_{1}d_{2}$, also $bd=d_{1}d_{2}$. Da $b$ primal ist, gilt $b=b_{1}b_{2}$ mit $b_{i}\mid d_{i}$.

Damit ist $ab=a_{1}b_{1}a_{2}b_{2}$ mit $a_{i}b_{i}\mid a_{i}d_{i}=c_{i}$, und folglich ist $ab$ primal. Mit Induktion folgt dann, dass beliebige Produkte primaler Elemente primal sind. ∎

Jetzt zeigen wir folgende Verallgemeinerung von Prop. 4:

###### Proposition 9.

Sei $R$ Rieszsch. Gilt dann $ab=c^{2}$ für $a,b,c\in R$ und sind $a$ und $b$ teilerfremd, dann gibt es eine Einheit $e\in R^{\times}$ derart, dass $ae$ und $be$ Quadrate in $R$ sind.

Bemerkung. Obwohl der Begriff eines größten gemeinsamen Teilers zweier beliebiger Ringelemente nur in GGT-Ringen sinnvoll ist, darf man in beliebigen Integritätsringen von “teilerfremden” Elementen reden: dies sind per definitionem solche, deren gemeinsame Teiler allesamt Einheiten sind. So sind z.B. $2$ und $3$ teilerfremd in $R=\mathbb{Z}[\sqrt{-5}\,]$, während $6$ und $2+2\sqrt{-5}$ in $R$ keinen ggT besitzen.

###### Beweis von Prop. 9.

Nach dem Vierzahlensatz gibt es $m,n,x,y\in R$ mit $a=mx$, $b=ny$ und $c=my=nx$. Wendet man den Vierzahlensatz auf die Gleichung $my=nx$ an, so folgt die Existenz von $r,s,t,u\in R$ mit $m=rs$, $y=tu$, $n=rt$ und $x=su$. Mit $a$ und $b$ sind natürlich auch $m$ und $n$ bzw. $x$ und $y$ teilerfremd, folglich sind $r$ und $u$ Einheiten in $R$. Mit $e=1/ru$ ist dann $ae=mxe=rs^{2}ue=s^{2}$ und $be=nye=rt^{2}ue=t^{2}$. ∎

Auch wenn sich einige von Euler ohne Beweis verwendete Tatsachen mit Euklids Vierzahlensatz begründen lassen, sind Rieszsche Ringe doch nur “fast” faktorielle Ringe. Betrachten wir zwei Faktorisierungen $a_{1}\cdots a_{m}=b_{1}\cdots b_{n}$, so folgt in Rieszschen Ringen nur, dass beide Faktorisierungen eine gemeinsame Verfeinerung besitzen: es existieren Elemente $c_{ij}\in R$ ($1\leq i\leq m$, $1\leq j\leq n$) mit $a_{i}=c_{i1}\cdots c_{in}$ und $b_{j}=c_{1j}\cdots c_{mj}$. Für $m=n=2$ ist dies gerade der Vierzahlensatz, der allgemeine Fall (der durch Induktion aus dem Vierzahlensatz folgt) heißt die “Schreiersche Verfeinerungseigenschaft”. Beispielsweise hat der Ring aller ganzen algebraischen Zahlen diese Verfeinerungseigenschaft, ist aber kein faktorieller Ring mangels irreduzibler Elemente.

Integritätsringe, in denen sich jedes von $0$ verschiedene Element als Produkt einer Einheit und irreduzibler Elemente schreiben lässt, nennt man atomar. Damit gilt der folgende

###### Satz 10.

Ein Integritätsring $R$ ist genau dann faktoriell, wenn $R$ Rieszsch und atomar ist.

###### Beweis.

In Rieszschen Ringen sind irreduzible Elemente prim nach Prop. 7; damit sind Faktorisierungen in irreduzible Elemente bekanntlich eindeutig. Ist umgekehrt $R$ faktoriell, so ist $R$ ein GGT-Ring und damit Rieszsch, und zweitens hat jedes Element $\neq 0$ eine Faktorisierung in irreduzible (sogar prime) Elemente. ∎

Diese Aussage ist (wegen Prop. 7) etwas schwächer als der bekannte Satz, wonach Integritätsringe genau dann faktoriell sind, wenn sie atomar sind und jedes irreduzible Element prim ist.

Der Euklidische Aufbau der Zahlentheorie kann wie folgt schematisiert werden:

$$\text{Euklid}\longrightarrow\text{GGT}\longrightarrow\text{Riesz}\longrightarrow\text{AP},$$

wobei AP für die Gültigkeit des Euklidischen Lemmas steht, also für die Eigenschaft, dass irreduzible Elemente (Atome) prim sind. Allgemeiner kann man folgende Inklusionen zeigen:

$$\begin{array}[]{cccccccccccc}\text{Euklid}&\subset&\text{HI}&\subset&\text{Bezout}&&&&&&\\ &&\cap&&\cap&&&&&&\\ &&\text{ZPE}&\subset&\text{GGT}&\subset&\text{Riesz}&\subset&\text{AP}\\ &&\cap&&&&&&&&\\ &&\text{atomar}&&&&&&&&\end{array}$$

Hierbei bezeichnen HI Hauptidealringe, ZPE faktorielle Ringe (also solche mit eindeutiger Zerlegung in Prim-Elemente), und AP Ringe, in denen alle Atome (also alle irreduziblen Elemente) prim sind. Bezoutringe sind solche, in denen je zwei Elemente $a,b$ einen ggT besitzen und sich dieser als $R$-Linearkombination von $a$ und $b$ schreiben lässt; gleichbedeutend damit ist, dass die Summe zweier Hauptideale wieder ein Hauptideal ist.

Während Hilbert die euklidische Geometrie auf eine moderne axiomatische Grundlage gestellt hat, ist eine entsprechende Untersuchung der euklidischen Zahlentheorie meines Wissens bisher nicht durchgeführt worden. Man kann sich beispielsweise fragen, in welchen Ringen Folgendes gilt: sind $a$ und $b$ teilerfremd (also jeder gemeinsame Teiler eine Einheit) und ist $a\mid bc$, dann gilt $a\mid c$. Der erste Teil des Beweises von Prop. 2 zeigt, dass dies in Rieszschen Ringen gilt; der zweite Teil des Beweises benutzt aber die Existenz des ggT, sodass wir nicht schließen können, dass solche Ringe auch Rieszsch sind. Andererseits sind Ringe mit dieser Eigenschaft AP. Man kann nun allgemein die Frage stellen, in welchen Integritätsringen die Propositionen aus Euklids Zahlentheorie gelten, d.h. welche Axiome man zu ihrem Beweis benötigt.

## 7. Rieszsche Gruppen

In diesem Abschnitt wollen wir auf einige Verallgemeinerungen des Vierzahlensatzes eingehen. Dazu werden wir etwas allgemeiner Rieszsche Gruppen untersuchen.

Sei $R$ ein Integritätsring mit Quotientenkörper $K$. Wir erinnern daran, dass $a\mid c$ für $a,c\in K^{\times}$ bedeutet, dass es ein $b\in R$ gibt mit $ab=c$. Für die Untersuchung von Teilbarkeitseigenschaften sind Einheiten irrelevant; es ist daher sinnvoll, statt $K^{\times}$ die Faktorgruppe $G(R)=K^{\times}/R^{\times}$ zu betrachten, die wir auch als Gruppe der von $(0)$ verschiedenen gebrochenen Hauptideale auffassen können; die Elemente von $G(R)$ bezeichnen wir vorläufig mit $aR^{\times}=(a)$. Die Gruppe $G(R)$ ist halbgeordnet durch $(a)\leq(b)$ genau dann, wenn $a\mid b$, d.h. wenn $\frac{b}{a}\in R$ ist. Weiter ist $(a)\leq(b)$ äquivalent mit $(ac)\leq(bc)$ für ein beliebiges $(c)\in G(R)$. Die Menge $G(R)^{+}=\{(g)\in G(R):(g)\geq(1)\}$ aller “positiven” Elemente besteht also aus allen ganzen Hauptidealen $\neq(0)$ und ist offenbar ein Monoid, das aus $R^{*}=R\setminus\{0\}$ durch Übergang zu Idealen, also durch Identifizieren assoziierter Elemente entsteht.

Wir wollen nun den Euklidischen Vierzahlensatz für $R$ in diese Sprache übersetzen. Ist $ad=bc$, so gilt $a\mid bc$, folglich $(a)\leq(b)(c)$ für die entsprechenden Hauptideale in $G(R)$. Nach dem Vierzahlensatz existieren $r,s,t,u\in R$ mit $a=rs$, $b=ru$, $c=ts$ und $d=tu$. Also gilt $r\mid b$ und $s\mid c$, und damit $(r)\leq(b)$ sowie $(s)\leq(c)$. Daher gilt

###### Proposition 11.

Sei $R$ ein Integritätsring. Dann gilt der Vierzahlensatz in $R$ genau dann, wenn $G(R)$ die folgende “Fuchssche Interpolationseigenschaft” $F_{2}$ besitzt: Sind $a,b,c\in G(R)^{+}$ und ist $a\leq bc$, dann gibt es eine Faktorisierung $a=rs$ mit $r,s\in G(R)^{+}$ derart, dass $r\leq b$ und $s\leq c$ ist.

Wir werden nun eine Reihe allgemeiner Interpolations- und Verfeinerungseigenschaften von halbgeordneten abelschen Gruppen $G$ definieren:

- Die “Fuchssche Interpolationseigenschaft” $F_{n}$: Sind $a$, $b_{1}$, …, $b_{n}\in G^{+}$, und ist $a\leq b_{1}\cdots b_{n}$, so gibt es $a_{i}\in G^{+}$ mit $a=a_{1}\cdots a_{n}$ und $a_{i}\leq b_{i}$ für $1\leq i\leq n$.

- Die “Rieszsche Interpolationseigenschaft” $R_{m,n}$: Sind $a_{1},\ldots,a_{m}$, $b_{1},\ldots,b_{n}\in G$ gegeben mit $a_{i}\leq b_{j}$ für alle $1\leq i\leq m$ und $1\leq j\leq n$, dann gibt es ein $c\in G$ mit $a_{i}\leq c\leq b_{j}$ für alle $i$ und $j$.

- Die “Schreiersche Verfeinerungseigenschaft” $S_{m,n}$: Sind $a_{1},\ldots,a_{m}$, $b_{1},\ldots,b_{n}\in G^{+}$ gegeben mit $a_{1}\cdots a_{m}=b_{1}\cdots b_{n}$, so gibt es Elemente $c_{ij}\in G^{+}$ ($1\leq i\leq m$, $1\leq j\leq n$) mit $a_{i}=c_{i1}\cdots c_{in}$ und $b_{j}=c_{1j}\cdots c_{mj}$.

- Die “Euklidische Verfeinerungseigenschaft” $E_{m,n}$: Sind $a,b_{i},c_{j}\in G^{+}$ und $a\leq b_{i}c_{j}$ für $i=1$, …, $m$ und $j=1$, …, $n$, dann gibt es eine Faktorisierung $a=rs$ mit $r,s\in G^{+}$, $r\leq b_{i}$ und $s\leq c_{j}$ für alle $1\leq i\leq m$ und $1\leq j\leq n$.

Die Eigenschaften $R_{2,0}$ und $R_{0,2}$ kann man so auffassen: zu $a_{1},a_{2}\in G$ gibt es ein $c\in G$ mit $a_{1}\leq c$ und $a_{2}\leq c$ (das ist $R_{2,0}$) bzw. ein $b\in G$ mit $b\leq a_{1}$ und $b\leq a_{2}$ (das ist $R_{0,2}$); halbgeordnete Gruppen mit dieser Eigenschaft nennt man gerichtet. Die Teilbarkeitsgruppen $G(R)$ von Integritätsringen sind automatisch gerichtet: zu $a_{1},a_{2}\in K^{\times}$ gibt es, wie man sofort sieht, immer ein $c\in K^{\times}$ mit $a_{1}\mid c$, $a_{2}\mid c$ (man wähle $c$ als das Produkt der (beliebig gewählten) Zähler von $a_{1}$ und $a_{2}$). Analog findet man immer ein $b\in K^{\times}$ mit $b\mid a_{1}$ und $b\mid a_{2}$.

Jetzt behaupten wir

###### Satz 12.

Für eine halbgeordnete gerichtete abelsche Gruppe $G$ sind folgende Eigenschaften gleichbedeutend:

- (1) In $G$ gilt $R_{2,2}$;

- (2) In $G$ gilt $R_{m,n}$ für alle $m,n\geq 0$;

- (3) In $G$ gilt $F_{2}$;

- (4) In $G$ gilt $F_{n}$ für alle $n\geq 1$;

- (5) In $G$ gilt $S_{2,2}$;

- (6) In $G$ gilt $S_{m,n}$ für alle $m,n\geq 1$;

- (7) In $G$ gilt $E_{1,1}$;

- (8) In $G$ gilt $E_{m,n}$ für alle $m,n\geq 1$;

- (9) In $G$ gilt $[1,a]\cdot[1,b]=[1,ab]$ für alle $a,b\in G^{+}$ (hier ist $[a,b]=\{r\in G:a\leq r\leq b\}$).

Die Voraussetzung, dass $G$ gerichtet ist, braucht man nur, um von $R_{2,2}$ auf $R_{m,n}$ schließen zu können. Die Beweise sind alle elementar (im Wesentlichen vollständige Induktion) und brauchen hier nicht vorgeführt zu werden.

Halbgeordnete abelsche Gruppen, welche die in Satz 12 angeführten Eigenschaften haben, nennt man nach L. Fuchs [13] Rieszsche Gruppen. Diese wurden erstmals von F. Riesz [25] 1940 untersucht, danach von Birkhoff [6] und H. Bauer [3]. In diesen Arbeiten findet man auch Teile des Beweises von Satz 12 und weitere zu 1 – 9 äquivalente Eigenschaften. Die Schreiersche Verfeinerungseigenschaft $S_{m,n}$ ist die Verallgemeinerung des Vierzahlensatzes, welche Kalmár zum Beweis des Fundamentalsatzes der Arithmetik benutzt hat. Im zweiten Teil werden wir schließlich die Euklidische Verfeinerungseigenschaft benötigen.

## Abschließende Bemerkungen

Wer sich näher mit der Zahlentheorie Euklids befasst, stößt schnell auf die zentrale Rolle seiner Proposition VII.19, des Vierzahlensatzes. Aber auch wer sich nur für die Geschichte der Zahlentheorie vor Gauß interessiert, muss Euklids zahlentheoretische Bücher, und insbesondere das zentrale Ergebnis VII.19, kennen: der oft formulierte Vorwurf, Euler hätte an manchen Stellen implizit ein Ergebnis von Gauß, nämlich die eindeutige Primzerlegung, verwendet, ist in dieser Form erstens ohnehin etwas anachronistisch und vor dem Hintergrund von Euklids VII.19 zweitens wohl auch nicht haltbar. Mit diesen Bemerkungen soll Euler nicht von jeglicher “Schuld” reingewaschen werden: eine erkleckliche Anzahl seiner Beweise sind nach heutigem Verständnis nicht rigoros, und nicht alle Lücken lassen sich mit Euklid füllen. Der Pauschalvorwurf aber, Euler hätte oft stillschweigend die eindeutige Primzerlegung benutzt, sollte vielleicht doch überdacht werden.

Part I. Euclid’s Fundamental Theorem of Arithmetic

> Abstract. In this article we present Euclid’s fundamental theorem of number theory and give evidence for the claim that this theorem, which is largely unknown today, was as familiar to number theorists before Gauss as the Gaussian version of the fundamental theorem is to us.
>
> In a second part we will explain the significance of Euclid’s fundamental theorem for modern algebra. Starting from rings in which Gauss’s Lemma holds, we will be led to notions such as integral closure and to Dedekind’s Prague theorem.

The fundamental theorem of arithmetic, i.e., the uniqueness of prime factorization in the natural numbers $\mathbb{N}$, was first explicitly formulated and proved by Gauss in his Disquisitiones Arithmeticae [14]. Occasionally one reads that this theorem goes back to Euclid. This is certainly not entirely wrong; it would be better, however, to pose the question somewhat differently: the main point is not whether Euclid knew that every number can be factored uniquely into primes. Most authors who studied, for example, the construction of perfect and amicable numbers were familiar with at least special cases of this result, and some (after Euclid, in particular al-Farisi, see [1], and Prestet, see [15]) also gave proofs à la Euclid. But it was only Gauss who turned unique prime factorization into a fundamental theorem.

What is interesting, therefore, is rather whether Euclid understood this result the way we do, i.e., whether he recognized its fundamental character. This was certainly not the case. This raises the question of what the foundation of Euclidean number theory actually was, and the answer is usually given by pointing to the fundamental character of the Euclidean algorithm. In Euclid, however, the main results of his number theory, in particular Euclid’s Lemma, according to which irreducible elements are prime, are all proved with the help of Proposition VII.19. In what follows we want to show that this little-known proposition was not only fundamental for Euclid, but was used by Euler and other number theorists as a “substitute” for unique prime factorization, and that even today, albeit under a different name, it still plays a certain role in modern algebra.

## 8. Unique prime factorization?

When one reads that Euclid knew and proved unique prime factorization, this statement refers to Euclid’s (cf. the editions of Euclid by Thaer [30] and Heath [16]):

> *Proposition IX.14. If a number be the least that is measured by prime numbers, it will not be measured by any other prime number except those originally measuring it.*

In other words: if $n=\operatorname{lcm}(p_{1},\ldots,p_{t})$ is the least common multiple of the $p_{j}$, then $p_{1}$, …, $p_{t}$ are the only prime factors of $n$. Apparently it was Heath [16, vol. II, p. 402] who saw unique prime factorization in this statement; in his commentary on IX.14 he writes:

> *In other words, a number can be resolved into prime factors in only one way.*

The fact that Euclid uses not the product but the smallest number divisible by $p_{1}$, …, $p_{t}$ is due to the fact that Euclid’s geometric language only allowed him to speak of products of two (plane numbers) or three numbers (solid numbers).

That he carries out the proof exemplarily for a number divisible by three different primes corresponds to the customs of Greek mathematics and is a consequence of the fact that the Greeks lacked the technique of mathematical induction.

The essential weakness of IX.14 compared with the theorem of unique prime factorization is the fact that IX.14 yields unique prime factorization only for products of distinct primes, i.e., for squarefree numbers; in the end, for a product $n=p_{1}^{a_{1}}p_{2}^{a_{2}}p_{3}^{a_{3}}$, IX.14 only says that $p_{1}$, $p_{2}$ and $p_{3}$ are the only prime factors of $n$.

Despite this shortcoming, Euclid’s IX.14, just like the theorem on unique prime factorization today, is proved using “Euclid’s Lemma” (Prop. VII.30), according to which $p\mid ab$ for prime $p$ always implies $p\mid a$ or $p\mid b$. What kept Euclid from a complete formulation and proof of the fundamental theorem of arithmetic was, on the one hand, certainly the inadequate language he had to use, and on the other hand the fact that IX.14 was anything but fundamental for Euclid, being not much more than a small lemma that he mentions in passing. Euclid does not use his Proposition IX.14 anywhere afterwards, and this observation alone forbids us to speak of a fundamental theorem in this context.

The foundation of Euclidean number theory is the existence of the Euclidean algorithm, and the fundamental theorem from which the central results are derived is Euclid’s Proposition VII.19, to which we now turn.

## 9. Euclid’s Proposition VII.19

In order to understand Euclid’s Proposition VII.19 we need his Definition VII.20:

> *Numbers are proportional when the first is the same multiple, or the same part, or the same parts, of the second that the third is of the fourth.*

That the first number is the same multiple of the second as the third is of the fourth means that there is a natural number $m$ with $a=mb$ and $c=md$. Similarly, “the same part” means that there is a divisor $n$ of $b$ and $d$ with $a=\frac{1}{n}b$ and $c=\frac{1}{n}d$; with $b=nx$ and $d=ny$ this gives $a=x$, $b=nx$, $c=y$, $d=ny$. Finally, “the same parts” means $a=\frac{m}{n}b$ and $c=\frac{m}{n}d$ for natural numbers $m,n$ with $n\mid b$ and $n\mid d$. Translated, this means:

Definition. For natural numbers $a,b,c,d\in\mathbb{N}$ the ratios $a:b$ and $c:d$ are proportional (i.e., $a:b=c:d$) if and only if there exist $m,n,x,y\in\mathbb{N}$ with

$$a=mx,\quad b=nx,\quad c=my,\quad d=ny.$$

Thus, for example, $6:2=9:3$ via $m=3$, $n=1$, $x=2$ and $y=3$. Now we can state

> *Proposition VII.19. If four numbers be proportional, the number produced from the first and fourth will be equal to the number produced from the second and third; and, if the number produced from the first and fourth be equal to that produced from the second and third, the four numbers will be proportional.*

Thus Euclid claims that $a:b=c:d$ if and only if $ad=bc$. In the subsequent Proposition VII.20 Euclid shows that the least numbers $a,b$ having the ratio $c:d$ divide these numbers $c$ and $d$, namely in such a way that $c=am$ and $d=bm$. Finally, VII.21 and VII.22 show that $a$ and $b$ are the least numbers with $a:b=c:d$ if and only if $a$ and $b$ are coprime.

We tend to identify Euclid’s proportions of numbers with modern fractions (for Euclid, proportions were not numbers, and he does not explain how to add proportions); in this language, Propositions VII.19 ff. are concerned with showing that every fraction can be written uniquely in lowest terms.

### Of numbers and magnitudes

Besides proportions of numbers, Euclid also treats proportions of magnitudes in Book V; these include angles, lengths, areas and volumes, i.e., objects that can vary continuously. All magnitudes of the same kind in Euclid have the following properties: they can be added, and they behave archimedeanly in the following sense: if $A$ and $B$ are magnitudes of the same kind (such magnitudes can be compared with respect to their size), then there always exists an $n\in\mathbb{N}$ such that $nB>A$.

For ratios $A:B$ and $C:D$ of magnitudes, a definition attributed to Eudoxus (Def. V.5) says that $A:B=C:D$ if and only if the following holds: for all natural numbers $m,n$ we have $mA<nB$ ($mA=nB$; $mA>nB$) if and only if $mC<nD$ ($mC=nD$; $mC>nD$).

With this one can show, for example, that similar polygons inscribed in circles are to one another as the squares on the diameters of the circles (Prop. XII.1), or that circles are to one another as the squares on their diameters (Prop. XII.2).

In order to make the differences between the definitions of proportionality for numbers and for magnitudes clear, we observe the following:

- Euclid’s definition of proportionality of numbers makes sense not only in $\mathbb{N}$, but in arbitrary multiplicatively written monoids.

- The definition of proportionality of magnitudes makes sense for all additively written monoids that are “archimedean” in the above sense.

In principle, numbers could also be regarded as magnitudes; Euclid, however, does not do this. The claim one sometimes encounters that Euclid consciously or unconsciously applied statements about proportions of magnitudes to numbers seems to me to be largely unfounded, and it does not fit well with the fact that the theory of proportions of numbers is considerably older than that of magnitudes.

## 10. Consequences of Euclid’s VII.19

At first sight, Euclid’s VII.19 is an inconspicuous result; in fact, however, it is quite an extraordinary one. In what follows we will briefly discuss some well-known consequences of VII.19. We begin with

###### Proposition 13.

Euclid’s Lemma follows from VII.19: all irreducible elements are prime.

###### Proof.

Let $p$ be irreducible and $p\mid bc$, i.e., $pd=bc$. By VII.19 there exist $m,n,x,y$ with $p=mx$, $b=nx$, $c=my$ and $d=ny$. Since $p$ is irreducible, $m$ or $x$ is a unit, and this implies $p\mid b$ in the first and $p\mid c$ in the second case. ∎

VII.19 also suffices to prove the following generalization of Euclid’s Lemma:

###### Proposition 14.

Euclid’s Proposition VII.19 for natural numbers is equivalent to the following result: if $a\mid bc$ and $\gcd(a,b)=1$, then $a\mid c$.

###### Proof.

Assume VII.19 holds. If $a\mid bc$, i.e., $ad=bc$ for some $d\in\mathbb{N}$, then there exist $m,n,x,y\in\mathbb{N}$ with $a=mx$, $b=nx$, $c=my$ and $d=ny$. Since $\gcd(a,b)=1$ we must have $x=1$, hence $a=m$ is a divisor of $c=my$.

Now let $ad=bc$, and put $x=\gcd(a,b)$. Then there exist $m,n\in\mathbb{N}$ with $a=mx$ and $b=nx$. Hence $md=nc$ and $\gcd(m,n)=1$; this implies $m\mid c$, i.e., $c=my$ for some $y\in\mathbb{N}$. But then $d=\frac{nc}{m}=ny$, i.e., (2) holds. ∎

Nowadays it is of course no problem to prove the uniqueness of prime factorization with the help of Prop. 14 (or Euclid’s Lemma). Using an idea of Zermelo [33], however, one can derive it directly from Euclid’s VII.19:

###### Proposition 15.

The uniqueness of factorization into irreducible elements follows from Euclid’s VII.19.

###### Proof.

If uniqueness were false, there would be a smallest natural number $N$ with two different factorizations. Let $p$ be an irreducible factor of the first factorization and write $N=ph$; similarly, let $q$ be an irreducible factor of the second factorization, and $N=qk$. From $ph=qk$, VII.19 gives the existence of $m,n,x,y\in\mathbb{N}$ with $p=mx$, $q=nx$, $k=my$ and $h=ny$. Since $p$ is irreducible, we must have $m=1$ or $x=1$. But then $p\mid q$ (and hence $p=q$) in the first and $p\mid k$ in the second case. In the second case we have $k<N$, so by the choice of $N$ the number $k$ has a unique factorization into irreducible elements; since $p\mid k$, the factor $p$ occurs in it, and hence also in the factorization of $k$ obtained from the second factorization of $N$ by omitting $q$. Thus in both cases $p$ also occurs in the second factorization, and cancelling $p$ yields a natural number $M=\frac{N}{p}<N$ with two different factorizations into irreducible elements: this contradiction to the minimality of $N$ proves the claim. ∎

Kalmár [19] (cf. Surányi [27, 28]) calls Euclid’s VII.19 the four number theorem and attributes it to Euler. The generalization to more numbers (starting from a factorization $a_{1}\cdots a_{i}=b_{1}\cdots b_{j}$) was also already known to Euler; it follows from the simple four number theorem by induction on the number of factors. Kalmár then observed that the uniqueness of prime factorization follows from this generalization (see also Bell [4, 5], Rosenthall [26] and Erdős & Surányi [9]), and Surányi [28, p. 44 ff.] gave a geometric proof of the four number theorem. It seems that nobody has so far noticed that the four number theorem is of Euclidean origin.

It is an easy exercise to prove, e.g. with the help of the theorem of unique prime factorization, the following result, which is used in many elementary investigations of diophantine equations:

###### Proposition 16.

If $a,b\in\mathbb{N}$ are coprime and $ab$ is a square, then $a$ and $b$ are also squares.

This proposition, too, is a simple consequence of Euclid’s VII.19, as is easily verified (we will come back to the proof in Prop. 21). Gauss was the first to point out in the Disquisitiones [14] that this result (or its generalization to $n$-th powers) follows from unique prime factorization in $\mathbb{Z}$. The converse conclusion, that Prop. 16 can only be proved with the help of the fundamental theorem of arithmetic, is often encountered, but false.

Euler, of whom it is often said that he used unique prime factorization unconsciously in his works or regarded it as obvious, mentioned Prop. 16 in his first paper [10] on diophantine questions:

> *Factum ex duobus pluribusque numeris inter se primis nec quadratum nec cubus nec ulla alia potestas esse potest, nisi singuli factores sint quadrata vel cubi vel eiusmodi aliae potestates.*

Instead of giving a proof, he then remarks:

> *Demonstratio huius Lemmatis facilis est atque ab Euclide iam est tradita, ita ut superfluum foret eam hic exponere.*

I do not know which of Euclid’s results Euler is referring to here. For squares, the claim follows relatively easily from Euclid’s theory of similar plane numbers (in modern terminology, similar plane numbers are numbers whose product is a square; cf. IX.1 and IX.2), and for higher powers, with somewhat more effort, from many of his propositions in Book VIII.

Thus where we would refer to unique prime factorization, i.e., to an introductory course in number theory or to Gauss’s Disquisitiones [14], Euler settles the matter with a reference to Euclid. It seems quite plausible to me that in other places as well, where we see a gap that can be closed by unique prime factorization, Euler would have dismissed any objections with a reference to Euclid.

In [11], for example, he introduces, for the study of amicable numbers, the sum $\sigma(n)$ of all divisors of $n\in\mathbb{N}$ and shows in Lemma 1 that $\sigma$ is multiplicative, i.e., that $\sigma(mn)=\sigma(m)\sigma(n)$ for coprime numbers $m,n$. Here is his proof: “For the product $mn$ has, first, the individual divisors of both factors $m$ and $n$, and is moreover divisible by the products of the divisors of $m$ and those of $n$. Therefore the sum of all divisors of $mn$ is equal to the product of $\sigma(m)$ and $\sigma(n)$.” Thus Euler uses the following lemma without proof:

###### Lemma 17.

Let $m$ and $n$ be coprime. Then every divisor $a$ of $mn$ can be written uniquely in the form $a=rs$ with $r\mid m$ and $s\mid n$.

Today we would derive this lemma without hesitation from the fundamental theorem of arithmetic; Euler, on the other hand, would presumably have referred to Euclid: the existence of $r$ and $s$ follows like this: $a\mid mn$ means $ab=mn$ for some $b\in\mathbb{N}$; Euclid’s VII.19 yields the existence of $r,s,t,u\in\mathbb{N}$ with $a=rs$, $b=tu$, $m=rt$ and $n=su$, and the claim follows. Uniqueness is clear as well: if $a=rs=r^{\prime}s^{\prime}$ with $r,r^{\prime}\mid m$ and $s,s^{\prime}\mid n$, then $r\mid r^{\prime}s^{\prime}$ and $\gcd(r,s^{\prime})\mid\gcd(m,n)=1$, hence $r\mid r^{\prime}$ by Prop. 14. Similarly $r^{\prime}\mid r$, so $r=r^{\prime}$ and $s=s^{\prime}$.

## 11. The gap

As we have seen, the validity of Euclid’s VII.19 is responsible for the uniqueness of factorization into irreducible elements in $\mathbb{N}$. A simple structure in which VII.19 no longer holds is the monoid $M=\{1,5,9,13,\ldots\}$ of all natural numbers $\equiv 1\bmod 4$ (in his lectures [18], Hilbert used the monoid of all natural numbers $\equiv 1\bmod 5$ in order to motivate the introduction of ideals). In $M$ we clearly have $21\cdot 21=9\cdot 49$ (this equation also shows immediately that the analogue of Prop. 16 does not hold in $M$), but $49:21\neq 21:9$; for (2) would imply the existence of $m,n,x,y\in M$ with $49=mx$, $21=nx=my$ and $9=ny$. Since $9$ is irreducible in $M$, we must have $n=1$ or $y=1$. In the first case $y=9$, hence $9\mid my=21$; in the second case $n=9$, and again $9\mid nx=21$; both are impossible.

On the other hand, one easily shows that $a:b=af:bf$ always holds for $a,b,f\in M$. Hence

$$49:21=49\cdot 9:21\cdot 9=21\cdot 21:21\cdot 9=21:9,$$

where we have applied the observation $a:b=af:bf$ twice. But as we have already seen, the equation $49:21=21:9$ is false. Where did we make the mistake? The equations $49:21=21\cdot 21:21\cdot 9$ and $21\cdot 21:21\cdot 9=21:9$ are, as one can also easily check directly, undoubtedly correct. The error in the argument above lies in the assumption that equality of proportions is transitive: from $a:b=c:d$ and $c:d=e:f$ it does not follow in general that $a:b=e:f$.

Taisbak discovered in [29] that Euclid left exactly this gap in the proof of his fundamental theorem VII.19: he used the transitivity of equality, but did not prove it. How to close this gap can be found in Taisbak [29] as well as in Pengelley & Richman [22]. The simple argument is based on showing that some of the numbers in the four number theorem can be chosen more or less “canonically” as greatest common divisors:

###### Lemma 18.

Let $a:b=c:d$. Then there exist $p,q,r,s\in\mathbb{N}$ with $a=pr$, $b=qr$, $c=ps$ and $d=qs$, where we may choose $r=\gcd(a,b)$ and $s=\gcd(c,d)$.

###### Proof.

From $a:b=c:d$ we get the existence of numbers $m,n,x,y\in\mathbb{N}$ with (2). Thus $x\mid\gcd(a,b)$ and $y\mid\gcd(c,d)$, hence there exist $i,j\in\mathbb{N}$ with $\gcd(a,b)=ix$ and $\gcd(c,d)=jy$. From $ix\mid a=mx$ and $ix\mid b=nx$ we obtain $i\mid m$ and $i\mid n$, i.e., $m=pi$ and $n=qi$ with $p,q\in\mathbb{N}$. In particular, $a=pix=p\cdot\gcd(a,b)$ and $b=q\cdot\gcd(a,b)$.

We now claim that $i\mid j$. By symmetry (the situation is symmetric under exchanging $(a,b,x)$ and $(c,d,y)$) we then also have $j\mid i$, hence $i=j$. But then we get, as desired, $c=my=piy=pjy=p\cdot\gcd(c,d)$ and $d=ny=qiy=qjy=q\cdot\gcd(c,d)$.

It remains to show $i\mid j$. From $m=pi$ and $n=qi$ we get $iy\mid my=c$ and $iy\mid ny=d$. Hence $iy\mid\gcd(c,d)=jy$, and therefore $i\mid j$ as claimed. ∎

With this we can prove the transitivity of equality as follows: let $a:b=c:d$ and $c:d=e:f$. By Lemma 18 there exist $p,q\in\mathbb{N}$ with $a=p\cdot\gcd(a,b)$, $b=q\cdot\gcd(a,b)$, $c=p\cdot\gcd(c,d)$ and $d=q\cdot\gcd(c,d)$. Applying the lemma a second time we find $p^{\prime},q^{\prime}\in\mathbb{N}$ with $c=p^{\prime}\cdot\gcd(c,d)$, $d=q^{\prime}\cdot\gcd(c,d)$, $e=p^{\prime}\cdot\gcd(e,f)$ and $f=q^{\prime}\cdot\gcd(e,f)$. Cancelling gives $p=p^{\prime}$ and $q=q^{\prime}$, and then certainly $a:b=e:f$.

Note that Lemma 18 does not hold in the monoid $M$ above, since in $M$ two numbers need not have a gcd. For example, the common divisors of $3^{2}\cdot 7\cdot 11$ and $3^{2}\cdot 7\cdot 19$ in $M$ are $1$, $3^{2}$ and $3\cdot 7$, but there is no greatest common divisor with respect to divisibility, i.e., no common divisor that is divisible by all common divisors.

## 12. Euclid or Pythagoras?

Numerous historians of mathematics attribute Euclid’s approach to number theory to the Pythagoreans. They are assumed to have arrived at their proportions by way of music: they had observed that the lengths of vibrating strings stand in simple ratios to one another when the corresponding tones sound harmonious. Thus the ratios $1:2$ and $2:3$ correspond to the octave and the fifth, respectively.

One of the first observations must then have been that certain proportions can be simplified: after all, $2:4=1:2$. Ultimately, this line of inquiry inevitably leads to the result that proportions can be reduced uniquely: if $m$ and $n$ are minimal with $a:b=m:n$, then $m\mid a$ and $n\mid b$; more precisely, there exists an $x\in\mathbb{N}$ with $a=mx$ and $b=nx$. But this is the content of Euclid’s Prop. VII.20. Afterwards, VII.22 shows that the minimal $m$ and $n$ are coprime.

Once VII.20 has been discovered empirically, and if $a:b=c:d$, it follows on the one hand that $a=mx$ and $b=nx$, and on the other hand that $c=my$ and $d=ny$. But this is exactly Euclid’s definition of proportionality of numbers, which thus arises quite naturally from the study of the most elementary properties of proportions.

According to van der Waerden [31], the Pythagoreans made this four number theorem the basis of their number theory, which Euclid later took over, together with its structure, essentially unchanged. Like other commentators before and after him, van der Waerden regarded Euclid’s definition of proportionality of numbers as a blunder rather than as a stroke of genius. The above considerations and, e.g., the proof of Lemma 17 show, however, that the definition is on the one hand quite natural, and that on the other hand the four number theorem is perfectly suited for proving fundamental results of diophantine analysis.

Besides the arguments given by van der Waerden for the claim that Euclid’s Book VII goes back to the Pythagoreans, one may also regard the missing proof of the transitivity of equality for proportions of numbers as evidence for it: if one bases the theory on the definition of equality of proportions given by Eudoxus, the proof of the transitivity of equality becomes almost trivial. Nevertheless, Euclid carried it out in V.11. This may be due to the fact that the theory of proportions of magnitudes goes back to Eudoxus, and that in his time the insight that such steps have to be proved was already widespread among mathematicians. In my opinion it is quite conceivable that the Pythagoreans simply overlooked the fact that the transitivity of equality of proportions of numbers is not trivial at all. That Euclid did not see this either, although he of course knew V.11, is more surprising, but could be explained by the fact that he took over the number theory of the Pythagoreans into his Book VII without major changes.

## 13. The four number theorem

In order to clarify the significance of Euclid’s four number theorem, we call integral domains in which this theorem holds Riesz domains. Thus in a Riesz domain $R$, $ad=bc$ with $a,b,c,d\in R$ implies the existence of $m,n,x,y\in R$ with $a=mx$, $b=nx$, $c=my$ and $d=ny$.

An element $a\in R$ is called primal if $a\mid bc$ for arbitrary $b,c\in R$ implies the existence of $r,s\in R$ with $a=rs$, $r\mid b$ and $s\mid c$. Note that $0$ and the units are always primal.

Clearly an integral domain is a Riesz domain if and only if every element of $R$ is primal. The following proposition shows that in Riesz domains all irreducible elements are prime:

###### Proposition 19.

Irreducible elements are primal if and only if they are prime.

###### Proof.

Let $a$ be prime and $a\mid cd$; then without loss of generality $a\mid c$. With $r=a$ and $s=1$ we then have $a=rs$, $r\mid c$ and $s\mid d$, i.e., $a$ is primal.

Now let $a$ be irreducible and primal. If $a\mid cd$, there exist $r,s$ with $a=rs$, $r\mid c$ and $s\mid d$. Since $a$ is irreducible, $r$ or $s$ – say $r$ – must be a unit. But then $s\mid d$ implies $a\mid d$, and so $a$ is prime. ∎

In Prop. VII.19, Euclid essentially showed that $\mathbb{Z}$ is a Riesz domain; his proof that irreducible elements in $\mathbb{N}$ are prime is essentially one half of the proof above.

A closer look at Euclid’s proof of VII.19 (or at its completion by Taisbak) shows that the four number theorem holds in all GCD domains (these are integral domains in which any two elements have a greatest common divisor), i.e., that every GCD domain is a Riesz domain.

At this point it should be pointed out that primal elements on the one hand and irreducible or prime elements on the other hand are of quite different nature: products of several irreducible (or prime) elements are no longer irreducible (or prime), apart from the trivial case of a single factor. For primal elements, on the other hand, we have:

###### Lemma 20.

Products of primal elements are primal.

###### Proof.

Let $a,b\in R$ be primal; if $a=0$ or $b=0$, then $ab=0$ is primal, so we may assume $a,b\neq 0$. Let $ab\mid c_{1}c_{2}$, i.e., $c_{1}c_{2}=abd$. Since $a$ is primal, there is a factorization $a=a_{1}a_{2}$ with $a_{i}\mid c_{i}$. Writing $c_{i}=a_{i}d_{i}$, we get $abd=c_{1}c_{2}=a_{1}a_{2}d_{1}d_{2}=ad_{1}d_{2}$, hence $bd=d_{1}d_{2}$. Since $b$ is primal, we have $b=b_{1}b_{2}$ with $b_{i}\mid d_{i}$.

Thus $ab=a_{1}b_{1}a_{2}b_{2}$ with $a_{i}b_{i}\mid a_{i}d_{i}=c_{i}$, and consequently $ab$ is primal. By induction it follows that arbitrary products of primal elements are primal. ∎

We now prove the following generalization of Prop. 16:

###### Proposition 21.

Let $R$ be a Riesz domain. If $ab=c^{2}$ for $a,b,c\in R$ and if $a$ and $b$ are coprime, then there is a unit $e\in R^{\times}$ such that $ae$ and $be$ are squares in $R$.

Remark. Although the notion of a greatest common divisor of two arbitrary ring elements only makes sense in GCD domains, one may speak of “coprime” elements in arbitrary integral domains: by definition, these are elements whose common divisors are all units. For example, $2$ and $3$ are coprime in $R=\mathbb{Z}[\sqrt{-5}\,]$, whereas $6$ and $2+2\sqrt{-5}$ do not have a gcd in $R$.

###### Proof of Prop. 21.

By the four number theorem there exist $m,n,x,y\in R$ with $a=mx$, $b=ny$ and $c=my=nx$. Applying the four number theorem to the equation $my=nx$ we get the existence of $r,s,t,u\in R$ with $m=rs$, $y=tu$, $n=rt$ and $x=su$. Since $a$ and $b$ are coprime, so are $m$ and $n$, as well as $x$ and $y$; consequently $r$ and $u$ are units in $R$. With $e=1/ru$ we then have $ae=mxe=rs^{2}ue=s^{2}$ and $be=nye=rt^{2}ue=t^{2}$. ∎

Even though some facts used by Euler without proof can be justified with Euclid’s four number theorem, Riesz domains are only “almost” factorial. If we consider two factorizations $a_{1}\cdots a_{m}=b_{1}\cdots b_{n}$, then in Riesz domains it only follows that both factorizations have a common refinement: there exist elements $c_{ij}\in R$ ($1\leq i\leq m$, $1\leq j\leq n$) with $a_{i}=c_{i1}\cdots c_{in}$ and $b_{j}=c_{1j}\cdots c_{mj}$. For $m=n=2$ this is just the four number theorem; the general case (which follows from the four number theorem by induction) is called the “Schreier refinement property”. For example, the ring of all algebraic integers has this refinement property, but it is not factorial since it has no irreducible elements.

Integral domains in which every nonzero element can be written as a product of a unit and irreducible elements are called atomic. Thus we have the following

###### Satz 22.

An integral domain $R$ is factorial if and only if $R$ is an atomic Riesz domain.

###### Proof.

In Riesz domains, irreducible elements are prime by Prop. 19; as is well known, this implies that factorizations into irreducible elements are unique. Conversely, if $R$ is factorial, then $R$ is a GCD domain and hence a Riesz domain, and secondly every element $\neq 0$ has a factorization into irreducible (even prime) elements. ∎

Because of Prop. 19, this statement is somewhat weaker than the well-known theorem according to which integral domains are factorial if and only if they are atomic and every irreducible element is prime.

Euclid’s construction of number theory can be schematized as follows:

$$\text{Euclid}\longrightarrow\text{GCD}\longrightarrow\text{Riesz}\longrightarrow\text{AP},$$

where AP stands for the validity of Euclid’s Lemma, i.e., for the property that irreducible elements (atoms) are prime. More generally, one can show the following inclusions:

$$\begin{array}[]{cccccccccccc}\text{Euclid}&\subset&\text{PID}&\subset&\text{Bezout}&&&&&&\\ &&\cap&&\cap&&&&&&\\ &&\text{UFD}&\subset&\text{GCD}&\subset&\text{Riesz}&\subset&\text{AP}\\ &&\cap&&&&&&&&\\ &&\text{atomic}&&&&&&&&\end{array}$$

Here Euclid denotes Euclidean domains, PID principal ideal domains, UFD factorial domains (i.e., those with unique factorization into prime elements), and AP domains in which all atoms (i.e., all irreducible elements) are prime. Bezout domains are those in which any two elements $a,b$ have a gcd that can be written as an $R$-linear combination of $a$ and $b$; equivalently, the sum of two principal ideals is again a principal ideal.

While Hilbert put Euclidean geometry on a modern axiomatic foundation, a corresponding investigation of Euclidean number theory has, to my knowledge, not yet been carried out. One may ask, for example, in which rings the following holds: if $a$ and $b$ are coprime (i.e., every common divisor is a unit) and $a\mid bc$, then $a\mid c$. The first part of the proof of Prop. 14 shows that this holds in Riesz domains; the second part of the proof, however, uses the existence of the gcd, so that we cannot conclude that such rings are also Riesz domains. On the other hand, rings with this property are AP. In general one may ask in which integral domains the propositions of Euclid’s number theory hold, i.e., which axioms are needed to prove them.

## 14. Riesz groups

In this section we will discuss some generalizations of the four number theorem. To this end we will study, somewhat more generally, Riesz groups.

Let $R$ be an integral domain with quotient field $K$. Recall that $a\mid c$ for $a,c\in K^{\times}$ means that there is a $b\in R$ with $ab=c$. Units are irrelevant for the study of divisibility properties; it therefore makes sense to consider, instead of $K^{\times}$, the factor group $G(R)=K^{\times}/R^{\times}$, which we can also regard as the group of nonzero fractional principal ideals; for the time being we denote the elements of $G(R)$ by $aR^{\times}=(a)$. The group $G(R)$ is partially ordered by $(a)\leq(b)$ if and only if $a\mid b$, i.e., if $\frac{b}{a}\in R$. Moreover, $(a)\leq(b)$ is equivalent to $(ac)\leq(bc)$ for arbitrary $(c)\in G(R)$. The set $G(R)^{+}=\{(g)\in G(R):(g)\geq(1)\}$ of all “positive” elements thus consists of all nonzero integral principal ideals and is clearly a monoid, which arises from $R^{*}=R\setminus\{0\}$ by passing to ideals, i.e., by identifying associated elements.

We now want to translate Euclid’s four number theorem for $R$ into this language. If $ad=bc$, then $a\mid bc$, hence $(a)\leq(b)(c)$ for the corresponding principal ideals in $G(R)$. By the four number theorem there exist $r,s,t,u\in R$ with $a=rs$, $b=ru$, $c=ts$ and $d=tu$. Thus $r\mid b$ and $s\mid c$, and hence $(r)\leq(b)$ as well as $(s)\leq(c)$. Therefore we have

###### Proposition 23.

Let $R$ be an integral domain. Then the four number theorem holds in $R$ if and only if $G(R)$ has the following “Fuchs interpolation property” $F_{2}$: if $a,b,c\in G(R)^{+}$ and $a\leq bc$, then there is a factorization $a=rs$ with $r,s\in G(R)^{+}$ such that $r\leq b$ and $s\leq c$.

We will now define a series of general interpolation and refinement properties of partially ordered abelian groups $G$:

- The “Fuchs interpolation property” $F_{n}$: if $a$, $b_{1}$, …, $b_{n}\in G^{+}$ and $a\leq b_{1}\cdots b_{n}$, then there exist $a_{i}\in G^{+}$ with $a=a_{1}\cdots a_{n}$ and $a_{i}\leq b_{i}$ for $1\leq i\leq n$.

- The “Riesz interpolation property” $R_{m,n}$: if $a_{1},\ldots,a_{m}$, $b_{1},\ldots,b_{n}\in G$ are given with $a_{i}\leq b_{j}$ for all $1\leq i\leq m$ and $1\leq j\leq n$, then there is a $c\in G$ with $a_{i}\leq c\leq b_{j}$ for all $i$ and $j$.

- The “Schreier refinement property” $S_{m,n}$: if $a_{1},\ldots,a_{m}$, $b_{1},\ldots,b_{n}\in G^{+}$ are given with $a_{1}\cdots a_{m}=b_{1}\cdots b_{n}$, then there exist elements $c_{ij}\in G^{+}$ ($1\leq i\leq m$, $1\leq j\leq n$) with $a_{i}=c_{i1}\cdots c_{in}$ and $b_{j}=c_{1j}\cdots c_{mj}$.

- The “Euclidean refinement property” $E_{m,n}$: if $a,b_{i},c_{j}\in G^{+}$ and $a\leq b_{i}c_{j}$ for $i=1$, …, $m$ and $j=1$, …, $n$, then there is a factorization $a=rs$ with $r,s\in G^{+}$, $r\leq b_{i}$ and $s\leq c_{j}$ for all $1\leq i\leq m$ and $1\leq j\leq n$.

The properties $R_{2,0}$ and $R_{0,2}$ can be interpreted as follows: for $a_{1},a_{2}\in G$ there is a $c\in G$ with $a_{1}\leq c$ and $a_{2}\leq c$ (this is $R_{2,0}$), and a $b\in G$ with $b\leq a_{1}$ and $b\leq a_{2}$ (this is $R_{0,2}$); partially ordered groups with this property are called directed. The divisibility groups $G(R)$ of integral domains are automatically directed: for $a_{1},a_{2}\in K^{\times}$ there is, as one sees immediately, always a $c\in K^{\times}$ with $a_{1}\mid c$, $a_{2}\mid c$ (choose $c$ as the product of the (arbitrarily chosen) numerators of $a_{1}$ and $a_{2}$). Similarly one always finds a $b\in K^{\times}$ with $b\mid a_{1}$ and $b\mid a_{2}$.

We now claim

###### Satz 24.

For a partially ordered directed abelian group $G$ the following properties are equivalent:

- (1) $R_{2,2}$ holds in $G$;

- (2) $R_{m,n}$ holds in $G$ for all $m,n\geq 0$;

- (3) $F_{2}$ holds in $G$;

- (4) $F_{n}$ holds in $G$ for all $n\geq 1$;

- (5) $S_{2,2}$ holds in $G$;

- (6) $S_{m,n}$ holds in $G$ for all $m,n\geq 1$;

- (7) $E_{1,1}$ holds in $G$;

- (8) $E_{m,n}$ holds in $G$ for all $m,n\geq 1$;

- (9) $[1,a]\cdot[1,b]=[1,ab]$ holds in $G$ for all $a,b\in G^{+}$ (here $[a,b]=\{r\in G:a\leq r\leq b\}$).

The assumption that $G$ is directed is only needed in order to pass from $R_{2,2}$ to $R_{m,n}$. The proofs are all elementary (essentially induction) and need not be given here.

Following L. Fuchs [13], partially ordered abelian groups having the properties listed in Theorem 24 are called Riesz groups. They were first studied by F. Riesz [25] in 1940, later by Birkhoff [6] and H. Bauer [3]. In these papers one also finds parts of the proof of Theorem 24 and further properties equivalent to 1 – 9. The Schreier refinement property $S_{m,n}$ is the generalization of the four number theorem that Kalmár used to prove the fundamental theorem of arithmetic. In the second part we will finally need the Euclidean refinement property.

## Concluding remarks

Anyone who studies Euclid’s number theory more closely will quickly come across the central role of his Proposition VII.19, the four number theorem. But anyone who is merely interested in the history of number theory before Gauss must also know Euclid’s number-theoretic books, and in particular the central result VII.19: the frequently voiced criticism that Euler in some places implicitly used a result of Gauss, namely unique prime factorization, is, first, somewhat anachronistic in this form anyway and, second, probably untenable in view of Euclid’s VII.19. These remarks are not meant to absolve Euler of all “guilt”: a considerable number of his proofs are not rigorous by today’s standards, and not all gaps can be filled with Euclid. The sweeping accusation, however, that Euler often tacitly used unique prime factorization should perhaps be reconsidered.

This article was published in Math. Semesterberichte 55 (2008), 181–195. The English translation was done with the help of Claude (anthropic).
