Pipeline{
    agent any{
        stages{
            stage('Checkout code'){
                steps{
                     checkout scm
                }
            }
            stage('Run extract.py'){
                steps{
                    bat 'python extract.py'
                }
            }

        }
    }
}