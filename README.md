# nbgrader i moodle_nbgrader

Correcció automàtica de quaderns (*notebooks*) de Jupyter, integrada amb el Campus Virtual (Moodle) de la Universitat Autònoma de Barcelona (UAB).

> **Novetat.** Tot el que feien els scripts d'aquest repositori (recollir les trameses del Moodle, tornar-hi les notes i la retroacció) ara ho fa **nbgrader**, en la versió amb suport de Moodle de <https://github.com/mmasdeu/nbgrader> (branca `plan-implementation`). Hi ha ordres noves, `nbgrader moodle_init`, `nbgrader moodle_collect` i `nbgrader moodle_export`, i uns botons al formgrader. L'script `moodle_nbgrader` d'aquest repositori només conserva les ordres antigues, que criden les noves. Aquestes instruccions han estat adaptades de <https://nbgrader.readthedocs.io/en/stable/user_guide/installation.html> i de <https://github.com/johnhw/moodle_nbgrader>.

## Instal·lació (només la primera vegada)

Cal l'nbgrader amb suport de Moodle, que s'instal·la des del codi (per això cal Node.js). Seguim les instruccions per a desenvolupadors de nbgrader, però amb aquest repositori:

```
$ mamba create -n nbgrader -c conda-forge python nodejs -y
$ mamba activate nbgrader

$ git clone https://github.com/mmasdeu/nbgrader
$ cd nbgrader
$ git checkout plan-implementation
$ pip install -e ".[dev,docs,tests]"
```

Per a les tasques amb Sage, cal tenir el nucli (*kernel*) de Sage al mateix entorn o disponible a Jupyter.

Si ja teniu una base de dades de notes (`gradebook.db`) d'abans, cal actualitzar-la un cop: `nbgrader db upgrade`.

**No cal clonar aquest repositori** (`moodle_nbgrader`) per treballar: les ordres són dins d'nbgrader. Només cal si voleu les ordres antigues (`python ~/moodle_nbgrader/moodle_nbgrader collect ...`); necessiten `pip install fire`.

## Creació d'un curs

Una carpeta per a cada curs, on es guarden les tasques i les entregues. Engegueu el JupyterLab en aquesta carpeta i, al menú, **Nbgrader → Set Up the Course for Moodle…**: el diàleg demana l'idioma i el nom del curs, i escriu els fitxers (si ja hi ha configuració o capçalera, no hi toca, tret que marqueu *Replace*). Els botons del Moodle del formgrader apareixen d'immediat, sense reiniciar. O bé, amb ordres:

```
$ nbgrader moodle_init AlgebraLineal
$ cd AlgebraLineal
$ jupyter lab
```

`moodle_init` hi deixa la configuració de la UAB (`nbgrader_config.py`: els textos que veuen els estudiants en lloc de la solució, la capçalera `source/header.ipynb` amb el NOM, COGNOMS i NIU, i els botons del Moodle), la carpeta `imports/` i un `README.md` amb aquests passos. No esborra mai res: si ja hi ha configuració, no la canvia (amb `--force` la substitueix). Per a un curs en castellà o en anglès, `--language=es` o `--language=en`.

## Creació d'una tasca

1. Al JupyterLab, el menú *Nbgrader → Formgrader*.
2. *+ Add new assignment...* (**no feu servir espais al nom!**). El llapis *Edit* fixa el nom i la data d'entrega.
3. El botó *+ notebook* de la fila afegeix un quadern: buit, un exemple o l'**examen** de mostra (en català: *Examen en català*).
4. Obriu el quadern i marqueu les cel·les amb el botó **Create assignment** de la barra d'eines (a cada cel·la apareix una etiqueta; un clic hi canvia el tipus, el nom i els punts). Una pregunta amb autocorrecció és **una sola cel·la**: la resposta, una línia `### AUTOGRADER TESTS` i les proves (també es poden amagar, `### BEGIN HIDDEN TESTS`); a l'estudiant li'n surten dues. Hi ha també preguntes de test.
5. *Generate* genera la versió de l'estudiant, i *Preview* o el botó **Student view** del quadern la mostren.
6. **Moodle: download** baixa la tasca generada (el quadern); pengeu-la al Campus Virtual.

## Avaluació de proves

Podeu comprovar que una tasca funciona tal com la voleu posant-hi dins una solució: creeu `submitted/JohnSmith/Examen/` amb el quadern, i feu `nbgrader autograde Examen` (veure el pas 6 de la secció següent).

## Correcció de la tasca

### Al Campus Virtual

1. *Visualitza totes les trameses*.
2. *Acció de qualificar* → *Descarrega totes les trameses*. **Cal desactivar** l'opció **Descarrega les trameses en carpetes** (al final de la pàgina).
3. Als *Paràmetres de la tasca*, dins *Tipus de retroacció*, habiliteu **Full de qualificació fora de línia** i **Fitxers de retroalimentació**.
4. Baixeu també el full de qualificacions: *Descarrega el full de càlcul per qualificar*.

### Amb el formgrader

5. A la fila de la tasca, **Moodle: import**: trieu el zip i el full (CSV). L'hora de cada tramesa es pot llegir del full ("Time of the submissions" → *From the worksheet*): així funcionen les penalitzacions per entrega tardana (vegeu les notes).
6. El botó del pas següent (*Autograde submissions*) du a la llista de trameses: **Autograde all** les corregeix totes, una darrere l'altra i amb el progrés; hi podeu fer també la part manual de la correcció.
7. **Moodle: export** genera la retroacció i escriu les notes, i en dona els enllaços:
   - `exports/Examen.csv` → per pujar com *Puja un full de qualificació*.
   - `exports/Examen_feedback.zip` → per pujar com *Penja múltiples fitxers de retroacció en un zip*.

Tot el cicle es fa al navegador, també la preparació del curs (el formgrader i la pàgina del Campus Virtual). Els fitxers passen entre el Campus Virtual i el formgrader per la carpeta de baixades del navegador.

### O amb ordres

Els mateixos passos, a la carpeta del curs:

```
$ cp tasca.zip imports/Examen.zip
$ cp full.csv  imports/Examen.csv

$ nbgrader moodle_collect Examen              # --timestamps=sheet per llegir les hores del full
$ nbgrader autograde Examen
$ nbgrader generate_feedback Examen
$ nbgrader moodle_export Examen               # --decimal=, si el Moodle vol coma decimal
```

(`--zip=` i `--csv=` permeten triar uns altres fitxers.)

## Notes

- **Estudiants.** L'identificador d'un estudiant és el principi (7 caràcters, el NIU) de la columna *Número ID* del full; el nom és el *Nom complet*. Tots els participants del full queden a la base de dades. Si un estudiant ha pujat més d'un quadern per a una tasca que en té un de sol, es recull el més recent (per la data que té al zip) i el missatge ho diu. Un quadern es recull amb el nom del quadern de la tasca, sigui quin sigui el nom del fitxer que ha pujat l'estudiant.
- **Idioma del Moodle.** Es reconeixen les columnes del full en català, castellà i anglès (el català és el de la UAB; el castellà i l'anglès són els noms habituals del Moodle, cal comprovar-los). Si el vostre en té d'altres, es poden donar a `c.MoodleCollector.column_names` i `c.MoodleExportPlugin.column_names`; l'error explica quines columnes hi ha.
- **Notes.** La nota que es torna al Moodle és la de la tramesa **després de la penalització per entrega tardana**, i mai menys de 0 (el Moodle no admet notes negatives, que les preguntes de test amb penalització poden donar). Es pot canviar el separador decimal.
- **Entregues tardanes.** Per defecte no es llegeix l'hora del full i res no és tardà. Amb `timestamps=sheet` es llegeix la columna *Darrera modificació (tramesa)* (en el fus horari de qui l'ha baixada: `c.MoodleCollector.timezone`, per defecte `Europe/Madrid`) i es compta amb la data d'entrega de la tasca i el mètode de `c.LateSubmissionPlugin` (per exemple 10 % per dia).
- **Comprovat amb dades inventades.** Aquesta integració s'ha provat amb fitxers que imiten els del Campus Virtual, no amb una exportació real: comproveu el primer cop el full de notes abans de pujar-lo (en particular el format de les dates, el separador decimal i els noms de les columnes d'altres idiomes).

## Ordres antigues

`python moodle_nbgrader collect|gradesheet|release_zip` segueixen funcionant, i criden les ordres d'nbgrader (`moodle_collect`, `moodle_export`). El full de qualificació amb les notes és ara `exports/<tasca>.csv` i la retroacció `exports/<tasca>_feedback.zip` (abans, `feedback_<tasca>.zip`).
