pipeline {
  agent any

  stages {
    
    stage('Checkout') {
      steps {
        checkout scm
      }
    }
    
    stage('Setup') {
      steps{
        sh ''' 
             python3 -m venv .venv
            .venv/bin/pip install -r requirements.txt
            .venv/bin/pip install pytest
         '''
      }
    }

    stage('Test'){
      steps{
        sh  '.venv/bin/pytest test_app.py -v'
      }
    }

    stage('Deploy'){
      steps{
         sh '''
             if [ -f flask.pid ]; then
                   kill "$(cat flask.pid)" 2>/dev/null || true
             fi
            
             mkdir -p "$WORKSPACE/runtime-data"

             export DATA_DIR="$WORKSPACE/runtime-data"
             export JENKINS_NODE_COOKIE=dontKillMe

             nohup .venv/bin/flask --app app run \
                 --host=0.0.0.0 \
                 --port=5001 \
                 > flask.log 2>&1 &
             echo $! > flask.pid
         '''
      }
    }
    
   stage('Verify') {
     steps{
       sh '''
          sleep 3
          curl http://localhost:5001
          echo "$BUILD_NUMBER" > version.txt 
       '''
      
      archiveArtifacts artifacts: 'app.py,requirements.txt,test_app.py,Jenkinsfile,version.txt'
     }
   }  
    

  }

}
