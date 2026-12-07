from django.db import migrations


DATOS_DEMO = [('5555555-5', '5555555-9', 'Dr. Rodrigo Soto Vega', 'T-20251001'),
 ('5555555-5', '5555555-9', 'Dr. Rodrigo Soto Vega', 'T-20251002'),
 ('5555555-5', '5555555-9', 'Dr. Rodrigo Soto Vega', None),
 ('6666666-6', '6666666-2', 'Dra. Valentina Mora', 'R-20251002'),
 ('6666666-6', '6666666-2', 'Dra. Valentina Mora', 'T-20251003'),
 ('7777777-7', '7777777-6', 'Dr. Francisco Lara', 'R-20251001'),
 ('7777777-7', '7777777-6', 'Dr. Francisco Lara', 'T-20251005'),
 ('8888888-8', '8888888-K', 'Dra. Carolina Rios', 'T-20251004'),
 ('9999999-9', '9999999-3', 'Dr. Pablo Castro', 'R-20251003')]


def corregir(apps, schema_editor):
    recetas = apps.get_model("recetas", "Receta").objects.using(schema_editor.connection.alias)
    for anterior, correcto, nombre, folio in DATOS_DEMO:
        recetas.filter(medico_rut=anterior, medico_nombre=nombre, folio=folio).update(medico_rut=correcto)


class Migration(migrations.Migration):
    dependencies = [("recetas", "0005_dispensacionreceta_retirado_por_nombre_and_more")]
    operations = [migrations.RunPython(corregir, migrations.RunPython.noop)]
