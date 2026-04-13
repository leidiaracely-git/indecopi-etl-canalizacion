pipeline {
    agent any

    stages {
        stage('Preparar') {
            steps {
                bat 'py --version'
                bat 'py -m pip install pandas openpyxl'
            }
        }

        stage('READ') {
            steps {
                bat 'py data_read.py'
            }
        }

        stage('TRANSFORM') {
            steps {
                bat 'py data_transform.py'
            }
        }

        stage('EXPORT') {
            steps {
                bat 'py data_export.py'
            }
        }
    }

    post {
        success {
            echo 'Proceso ETL ejecutado correctamente.'
            /*
            emailext(
                subject: 'ETL OK - Reclamos INDECOPI',
                body: 'El pipeline terminó correctamente. Revisar el archivo 03_reporte_reclamos_indecopi.xlsx',
                to: 'correo@dominio.com'
            )
            */
        }
        failure {
            echo 'Proceso ETL finalizado con error.'
            /*
            emailext(
                subject: 'ETL ERROR - Reclamos INDECOPI',
                body: 'El pipeline presentó un error. Revisar Console Output en Jenkins.',
                to: 'correo@dominio.com'
            )
            */
        }
    }
}
