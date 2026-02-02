pipeline {
    agent any 

    stages {
        stage('Checkout Code') {
            steps {
                git 'https://github.com' // Replace with your repo URL
            }
        }
        stage('Build Docker Image') {
            steps {
                script {
                    // Build the image and tag it with the build number
                    def imageName = "YOUR_DOCKERHUB_USERNAME/hello-world-apache:${env.BUILD_NUMBER}"
                    dockerImage = docker.build(imageName, '.')
                }
            }
        }
        stage('Run Docker Container') {
            steps {
                script {
                    // Stop and remove existing container with the same name if it exists, then run the new one
                    sh 'docker stop hello-world-apache || true'
                    sh 'docker rm hello-world-apache || true'
                    sh "docker run -d --name hello-world-apache -p 80:80 ${dockerImage.id}"
                }
            }
        }
    }
}
