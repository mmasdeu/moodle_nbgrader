c = get_config()

# Nom del curs
c.CourseDirectory.course_id = "NOM_DEL_CURS"

# Capçalera de totes les tasques (nom, cognoms i NIU de l'estudiant)
c.IncludeHeaderFooter.header = "source/header.ipynb"

# El que reben els estudiants en lloc de la solució
c.ClearSolutions.begin_solution_delimeter = 'BEGIN SOLUTION'
c.ClearSolutions.end_solution_delimeter = 'END SOLUTION'
c.ClearSolutions.code_stub = {'sage': '# ESCRIVIU EL CODI AQUÍ', 'python': '# ESCRIVIU EL CODI AQUÍ'}
c.ClearSolutions.text_stub = 'ESCRIVIU LA RESPOSTA AQUÍ'

# Campus Virtual (Moodle): botons per baixar la tasca, importar les trameses i exportar les notes
c.FormgradeExtension.moodle = True

# Penalització per entrega tardana: l'hora de la tramesa es llegeix del full de qualificació
# c.MoodleCollector.timestamp_source = 'sheet'
# c.MoodleCollector.timezone = 'Europe/Madrid'
# c.LateSubmissionPlugin.penalty_method = 'percent_per_day'
# c.LateSubmissionPlugin.penalty_percent = 10
