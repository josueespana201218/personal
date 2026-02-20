from django.core.management.base import BaseCommand
from django.db import connection
from django.core.management import call_command

class Command(BaseCommand):
    help = 'Crea la tabla core_persona automáticamente'

    def handle(self, *args, **options):
        self.stdout.write("🔄 Ejecutando migraciones...")
        try:
            call_command('migrate', verbosity=1)
            self.stdout.write(self.style.SUCCESS('✅ ¡Migraciones completadas!'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Error: {e}'))
            
            # Si hay error, crear tabla manualmente
            self.stdout.write("📝 Creando tabla manualmente...")
            with connection.cursor() as cursor:
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS core_persona (
                        id INTEGER PRIMARY KEY,
                        nombre TEXT NOT NULL,
                        apellido TEXT NOT NULL,
                        email TEXT NOT NULL,
                        telefono TEXT NOT NULL,
                        fecha_nacimiento DATE NOT NULL,
                        genero TEXT NOT NULL,
                        nacionalidad TEXT NOT NULL,
                        direccion TEXT NOT NULL,
                        ciudad TEXT NOT NULL,
                        pais TEXT NOT NULL,
                        estado_civil TEXT NOT NULL,
                        ocupacion TEXT,
                        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
            self.stdout.write(self.style.SUCCESS('✅ Tabla creada manualmente'))
