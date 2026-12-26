# Project Structure

```
.
├── Dockerfile
├── Jenkinsfile
├── ansible
│   ├── inventory
│   │   └── hosts.ini
│   └── playbooks
│       └── deploy.yml
├── app.py
├── bind-demo.txt
├── configmap.yaml
├── deployment.yaml
├── docker-compose.yml
├── pvc.yaml
├── requirements.txt
├── service.yaml
├── test_app.py
└── tharunraj_230701362_README.md
```




# Q1.
## Screenshots:(created epic , made six stories in backlog , started a sprint with it and moved through different stages)
<img width="1891" height="987" alt="image" src="https://github.com/user-attachments/assets/899407b0-2456-4863-9d39-d7a8995c7d66" />
<img width="1917" height="977" alt="Screenshot 2026-12-26 161809" src="https://github.com/user-attachments/assets/1dc8d305-501e-4f69-a139-62d3e4cb428b" />
<img width="1906" height="915" alt="image" src="https://github.com/user-attachments/assets/d903fb04-2aef-442d-9bf2-3f2ae95816fc" />
<img width="1905" height="1022" alt="image" src="https://github.com/user-attachments/assets/3ffe8dc7-5b99-47ba-82fa-496dec5708c7" />


# Q2.
## Commands:
1. docker version
2. docker info
3. docker run -d --name web-test -p 8081:80 nginx
4. docker ps
5. docker ps -a
6. docker logs web-test
7. docker exec -it web-test sh
8. docker inspect webtest
9. docker stop web-test
10. docker restart web-test
11. docker rm -f web-test

## Difference between an image and container: 
   An Image is the blueprint of a container, it serves as the template for creating containers, defines base image , working dir, installations, port and initial command to executed . Containers are running instances of an image. Many containers can be created from one image. 

## Screenshots:
<img width="898" height="673" alt="image" src="https://github.com/user-attachments/assets/a0820eb1-a6cb-490f-8562-3bf4cc381b01" />
<img width="886" height="1015" alt="image" src="https://github.com/user-attachments/assets/34f9f222-79b6-4062-aab5-e3cee1125a83" />
<img width="975" height="975" alt="image" src="https://github.com/user-attachments/assets/faff0520-32b0-4c96-a802-d2aa78ad475d" />
<img width="1906" height="972" alt="image" src="https://github.com/user-attachments/assets/f62daf59-6a82-4de4-9f8d-2b1b87db11c0" />
<img width="1832" height="902" alt="image" src="https://github.com/user-attachments/assets/51ecc329-fb66-4a19-a3b7-e8cfe1a1fa4a" />
<img width="1223" height="827" alt="image" src="https://github.com/user-attachments/assets/2cdbe207-f567-4fc8-8083-37a8b6ed881d" />
<img width="1917" height="428" alt="image" src="https://github.com/user-attachments/assets/a1d46042-47af-4fa5-ba2a-a14a36051a7b" />

# Q3.
## Commands:
1. docker pull python:3.12-slim
2. docker pull nginx:alpine
3. docker pull python:3.12
4. docker images 
5. docker images --digests


## Why a latest tag in production is risky:
 The latest tag pulls the latest version of the image. It doesnt guarantee if the image is stable and
doesnt have compatibility issues , it can have unexpected updates and deployment and debugging issues.

## Screenshots:
<img width="1691" height="647" alt="image" src="https://github.com/user-attachments/assets/d9171ef0-8215-4285-a9d6-837af6e369ce" />
<img width="1897" height="1027" alt="image" src="https://github.com/user-attachments/assets/ac999657-3529-4756-a746-335a9ba97f4e" />
<img width="1872" height="410" alt="image" src="https://github.com/user-attachments/assets/cc420f6f-16bd-4e75-9829-285decfd26a7" />

The size of the slim image is much lesser than that of the regular image , the slim image is approximately 89% smaller .

# Q4.
## Commands:
1. docker build -t hello-app:v1  .
2. docker build -t hello-app:v2  .
3. docker run -d --name hello-app hello-app:v2
4. docker history hello-app:v2
5. docker login
6. docker tag hello-app:v1 tharunrajilayaraja/hello-app:v1
7. docker push tharunrajilayaraja/hello-app:v1

## Dockerfile
```
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

RUN useradd --create-home --uid 10001 appuser && mkdir -p /data && chown -R appuser:appuser /data

COPY app.py .

USER appuser

EXPOSE 5000

CMD ["python","app.py"]
```
## .dockerignore
```
__pycache__
.git
.gitignore
.env
venv
.venv
*.log
```
## requirements.txt
``` flask ```

## Screenshots:
<img width="1055" height="572" alt="image" src="https://github.com/user-attachments/assets/8f12a2bc-652d-4f40-b323-36fd58a0c57b" />
<img width="912" height="585" alt="image" src="https://github.com/user-attachments/assets/57eacbe2-5501-4cd0-904b-cd58946877ac" />
<img width="932" height="67" alt="image" src="https://github.com/user-attachments/assets/e8bad9e6-b07d-4a8e-bc8b-91c06dbd3551" />
<img width="1340" height="782" alt="image" src="https://github.com/user-attachments/assets/08422329-2fe0-4b48-abf3-38b24e93c5f8" />
<img width="1152" height="526" alt="image" src="https://github.com/user-attachments/assets/06bd2ec4-9e6d-48db-ba80-b18ee5eb1ef2" />
<img width="1892" height="742" alt="image" src="https://github.com/user-attachments/assets/ed0f6ac3-2b55-4125-9a72-5119c357554c" />
<img width="1908" height="223" alt="image" src="https://github.com/user-attachments/assets/ccc22e8b-1b59-42a4-adb6-45c583457048" />

# Q5.
## Commands:
1. docker volume create hello-data
2. docker volume inspect hello-data
3. docker run -d --name hello-app -p 5001:5000 -v hello-data:/data hello-app:v2
4. docker rm -f hello-app
5.  docker run -d --name bind-test -v .:/app -w /app python:3.12-slim sleep infinity
6.  echo "This is for checking bind mount" > bind-demo.txt
7.  docker exec bind-test cat /app/bind-demo.txt

## Docker volumes vs bind mounts:
  docker volumes are managed by docker , whereas bind mounts are managed using host file systems. Volumes are suitable for persistent data storage, bind mounts are suitable for development and code sharing. In volumes docker decides where data is stored , in bind mounts the uses the host directory and files.

## Screenshots:
<img width="905" height="746" alt="image" src="https://github.com/user-attachments/assets/b3351f24-b21d-4067-b2ef-98123826b502" />
### Before Deletion:
<img width="1917" height="190" alt="image" src="https://github.com/user-attachments/assets/b1c2bede-c73a-41b5-a062-fa0554f6eb23" />
### After Deletion and Running (The Visit Count Persists even after deletion and creating a new Container)
<img width="1893" height="116" alt="image" src="https://github.com/user-attachments/assets/a7fe32cc-c9ae-48a5-a980-9a88afd88d14" />
<img width="1676" height="385" alt="image" src="https://github.com/user-attachments/assets/5be9b347-d890-4d74-8900-bdcb008661a3" />

# Q6.
## Commands:
1. docker network create --driver bridge hello-net
2.  docker network ls
3.  docker run -d --name web1 --network hello-net hello-app:v2
4.  docker run -d --name web2 --network hello-net hello-app:v2
5.  docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
6.  docker run -d --name web1 --network bridge  hello-app:v2
7.  docker run -d --name web1 --network bridge  hello-app:v2
8.  docker network inspect hello-net

## Why the first call worked and the second didn't:
  Docker does DNS resolution for custom bridge networks, so the "web1" got resolved into its IP address. But in the second call the containers were on default bridge network which docker does not provide DNS resolution,  resulting in an error.

## Screenshots:
<img width="1120" height="237" alt="image" src="https://github.com/user-attachments/assets/49df523d-465e-44e8-8893-c1e32ab6e152" />
<img width="1820" height="691" alt="image" src="https://github.com/user-attachments/assets/b3040517-6a2d-43f1-9e86-40cc3f228a86" />
<img width="1163" height="962" alt="image" src="https://github.com/user-attachments/assets/99e1fce9-bc99-414c-9725-7bde43167073" />

# Q7.
## Commands:
1. docker compose up -d --build
2. docker compose ps
3. docker compose down
4. docker volume ls

## docker-compose.yml
```
services:


  web1:
    build: .
    container_name: web1
    ports:
      - "5000:5000"
    volumes:
      - hello-data:/data
    networks:
      - hello-network
    environment:
      - GREETING=${GREETING}
    healthcheck:
      test: ["CMD","python","-c","import urllib.request;urllib.request.urlopen('http://localhost:5000')"]
      interval: 10s
      timeout: 10s
      retries: 4
      start_period: 10s

  web2:
    build: .
    container_name: web2
    ports:
      - "5003:5000"
    volumes:
      - hello-data:/data
    networks:
      - hello-network
    environment:
      - GREETING=${GREETING}
    depends_on:
      web1:
        condition: service_healthy

volumes:
  hello-data:

networks:
  hello-network:
    driver: bridge
```

## .env
``` GREETING=Hello from Docker Compose ```

## Screenshots:
<img width="1095" height="883" alt="image" src="https://github.com/user-attachments/assets/62709463-aedf-466e-be9b-8c911aa11058" />
<img width="1237" height="547" alt="image" src="https://github.com/user-attachments/assets/d5bbcf84-cf12-4630-a6c5-6fcf0f177b2a" />
<img width="1491" height="90" alt="image" src="https://github.com/user-attachments/assets/65c1b715-f97f-4b28-9cc3-13f97807edc6" />
<img width="792" height="450" alt="image" src="https://github.com/user-attachments/assets/26499005-84cc-4097-bf34-15994bc61a89" />

# Q8.
## Command:
1. minikube start --driver docker
2. minikube status
3. kubectl cluster-info
4. kubectl get nodes
5. kubectl get pods -n kube-system
6. kubectl create namespace capstone
7. kubectl get namespaces
8. minikube image load hello-app:v2
9. minikube image ls | grep hello-app

## Answers:
1. API Server - Acts as the entry point to Kubernetes, receiving and processing requests from users and other components.
2. Scheduler - Selects a suitable worker node for newly created pods based on available resources and scheduling requirements.
3. etcd - Stores Kubernetes cluster data, configuration and desired state as a distributed key-value store.
4. Kubelet - Runs on every node, responsible for managing the containers in pods, i.e that they are running and healthy.


## Screenshot:
<img width="1058" height="1035" alt="image" src="https://github.com/user-attachments/assets/63e11bb9-9789-4f63-b710-bc3539d86ecf" />

# Q9.
## Commands:
1. kubectl apply -f deployment.yaml
2. kubectl get deployments -n capstone
3. kubectl apply -f service.yaml
4. kubectl get svc -n capstone
5.  minikube service hello-app-service -n capstone --url
6.  kubectl scale deployment hello-app --replicas 4 -n capsne
7.  kubectl get pods -n capstone
8.  kubectl delete pod hello-app-5dfcb8f7fc-fg4n5 -n capstone
9.  docker tag hello-app:v2 hello-app:v3
10.  minikube image load hello-app:v3
11.  kubectl set image deployment/hello-app hello-app=hello-app:v3 -n capstone
12.   kubectl rollout status deployment/hello-app -n capstone
13.   kubectl rollout history deployment/hello-app -n capstone
deployment.apps/hello-app
14. kubectl rollout undo deployment/hello-app -n capstone
15. kubectl rollout status deployment/hello-app -n capstone

## Readiness and Liveliness Probe
These probes increase the requests done, i.e increments the visit count as both of them sends Http GET requests to the applications root endpoints.
Readiness Probe - checks if the application is ready to receive traffic
Liveliness Probe - checks if the application is live and running


## deployment.yaml:
```
apiVersion: apps/v1
kind: Deployment

metadata:
  name: hello-app
  namespace: capstone
  labels:
    app: hello-app

spec:
  replicas: 2

  selector:
    matchLabels:
      app: hello-app

  template:
    metadata:
      labels:
        app: hello-app

    spec:
      containers:
        - name: hello-app
          image: hello-app:v2
          imagePullPolicy: IfNotPresent

          ports:
            - containerPort: 5000

          resources:
            requests:
              cpu: "100m"
              memory: "128Mi"
            limits:
              cpu: "500m"
              memory: "256Mi"

          readinessProbe:
            httpGet:
              path: /
              port: 5000
            initialDelaySeconds: 5
            periodSeconds: 10

          livenessProbe:
            httpGet:
              path: /
              port: 5000
            initialDelaySeconds: 10
            periodSeconds: 15
```
## service.yaml:
```
apiVersion: v1
kind: Service

metadata:
  name: hello-app-service
  namespace: capstone

spec:
  type: NodePort

  selector:
    app: hello-app

  ports:
    - port:  5000
      targetPort: 5000
      nodePort: 30080
      protocol: TCP
```
## Screenshots:
<img width="1887" height="1067" alt="image" src="https://github.com/user-attachments/assets/01547975-56b6-41e5-b80e-a0448bab6494" />
<img width="1913" height="687" alt="image" src="https://github.com/user-attachments/assets/980bc17a-ac15-47b6-94d1-109158abf098" />

# Q10:
## Commands:
1. kubectl apply -f pvc.yaml
2. kubectl  get pv
3. kubectl  get pvc -n capstone
4. kubectl apply -f deployment.yaml
5. kubectl rollout status deployment/hello-app -n capstone
6. kubectl get pods -n capstone
7. minikube service hello-app-service -n capstone --url
8. kubectl delete pod hello-app-7c78cd5656-fxk5w -n capstone
9. kubectl apply -f configmap.yaml
10. kubectl exec deployment/hello-app -n capstone -- cat /config/message.txt

## deploymet.yaml
```
apiVersion: apps/v1
kind: Deployment

metadata:
  name: hello-app
  namespace: capstone
  labels:
    app: hello-app

spec:
  replicas: 1

  selector:
    matchLabels:
      app: hello-app

  template:
    metadata:
      labels:
        app: hello-app

    spec:

      securityContext:
        fsGroup: 10001
      containers:
        - name: hello-app
          image: hello-app:v2
          imagePullPolicy: IfNotPresent

          ports:
            - containerPort: 5000

          volumeMounts:
            - name: config-storage
              mountPath: /config
              readOnly: true
            - name: hello-storage
              mountPath: /data

          resources:
            requests:
              cpu: "100m"
              memory: "128Mi"
            limits:
              cpu: "500m"
              memory: "256Mi"

          readinessProbe:
            httpGet:
              path: /
              port: 5000
            initialDelaySeconds: 5
            periodSeconds: 10

          livenessProbe:
            httpGet:
              path: /
              port: 5000
            initialDelaySeconds: 10
            periodSeconds: 15
      volumes:
        - name: config-storage
          configMap:
            name: hello-config
        - name: hello-storage
          persistentVolumeClaim:
            claimName: hello-data-pvc
```

## configmap.yaml
```
apiVersion: v1
kind: ConfigMap

metadata:
  name: hello-config
  namespace: capstone

data:
  message.txt: |
    This is config data stored in Kubernetes Configmap
    THis file is mounted inside app Pod.
```

## pvc.yaml
```
apiVersion: v1
kind: PersistentVolumeClaim

metadata:
  name: hello-data-pvc
  namespace: capstone

spec:
  accessModes:
    - ReadWriteOnce

  resources:
    requests:
      storage: 1Gi
```

## emptydir vs pvc:
An emptydir is a temporary storage for pod associated data. The data in it will not persist if the pod is deleted. However pod restart normally retains the data. Can be used as a  temporary cache.

A pvc is a storage provisioned through pv . The data survives pod deletion. Can be used to store database files and app data.


## Screenshots:
<img width="1585" height="367" alt="image" src="https://github.com/user-attachments/assets/dbf64d43-3780-49dc-afd5-424932fa9aa6" />
<img width="1311" height="912" alt="image" src="https://github.com/user-attachments/assets/518c77ae-460d-43c2-8f6c-625c910afd44" />

<img width="948" height="97" alt="image" src="https://github.com/user-attachments/assets/a25ae829-d382-428c-870a-172c234be3bb" />
After Pod Deletion (the count jumps as probes also makes requests, but it never drops to zero as the visit count is maintained persistently)
<img width="952" height="122" alt="image" src="https://github.com/user-attachments/assets/0dcc1ca3-59c0-4a48-93ae-e8d1d1afe72f" />

# Q11.
## Command:
1. ansible-playbook -i inventory/hosts.ini playboks/deploy.yml --syntax-check
2. ansible-playbook -i inventory/hosts.ini playboks/deploy.yml

## hosts.ini
```
[localservers]
localhost ansible_connection=local
```

## deploy.yml
```
---
- name: Deloy Flask app
  hosts: localservers
  connection: local

  vars:
    image_name: hello-app
    image_tag: v2
    app_port: 5002
    app_dir: "/home/tharunraj/hello-app"

  tasks:
    - name: Create application directory
      file:
        path: "{{ app_dir }}"
        state: directory

    - name: Copy app file
      copy:
        src: "{{ item }}"
        dest: "{{ app_dir }}/"
      loop:
        - ../../app.py
        - ../../requirements.txt
        - ../../Dockerfile
        - ../../.dockerignore

    - name: Build image
      docker_image:
        name: "{{ image_name }}"
        tag: "{{ image_tag }}"
        source: build
        build:
          path: "{{ app_dir }}"

    - name: Run application container
      docker_container:
        name: hello-ansible
        image: "{{ image_name }}:{{ image_tag }}"
        state: started
        published_ports:
          - "{{ app_port }}:5000"

    - name: Check app url
      uri:
        url: "http://localhost:{{ app_port }}"
        status_code: 200
      register: result
      until: result.status == 200
      retries: 10
      delay: 3
```

## Screenshots
<img width="1917" height="707" alt="image" src="https://github.com/user-attachments/assets/48f7a307-7e8e-4515-b4e8-e76c651fbedd" />
<img width="1883" height="590" alt="image" src="https://github.com/user-attachments/assets/b69b8b75-c6a3-4f54-90e3-b107684abbf2" />

# Q12

## Running Jenkins as a Docker container.

## Commands
1. docker run --name jenkins \
  -p 8080:8080 \
  -p 50000:50000 \
  -v jenkins_home:/var/jenkins_home \
  --restart unless-stopped \
  jenkins/jenkins:lts

2. docker exec -u root -it jenkins bash (and installed python3 python3-venv and curl inside the container)

## Jenkinsfile
```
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
```

## test_app.py
```
import importlib
import app

def test_home_route(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    
    importlib.reload(app)

    client = app.app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Welcome to Python Application!" in response.data

```


## Console Output
```
Started by user Tharunraj Ilayaraja

Obtained Jenkinsfile from git https://github.com/Tharunraj-Ilayaraja/DevOps-Capstone-Project
[Pipeline] Start of Pipeline
[Pipeline] node
Running on Jenkins
 in /var/jenkins_home/workspace/Final-Capstone-Pipeline
[Pipeline] {
[Pipeline] stage
[Pipeline] { (Declarative: Checkout SCM)
[Pipeline] checkout
Selected Git installation does not exist. Using Default
The recommended git tool is: NONE
No credentials specified
 > git rev-parse --resolve-git-dir /var/jenkins_home/workspace/Final-Capstone-Pipeline/.git # timeout=10
Fetching changes from the remote Git repository
 > git config remote.origin.url https://github.com/Tharunraj-Ilayaraja/DevOps-Capstone-Project # timeout=10
Fetching upstream changes from https://github.com/Tharunraj-Ilayaraja/DevOps-Capstone-Project
 > git --version # timeout=10
 > git --version # 'git version 2.47.3'
 > git fetch --tags --force --progress -- https://github.com/Tharunraj-Ilayaraja/DevOps-Capstone-Project +refs/heads/*:refs/remotes/origin/* # timeout=10
 > git rev-parse refs/remotes/origin/main^{commit} # timeout=10
Checking out Revision 91666e0b335cf8b863077b1a149a712049deb428 (refs/remotes/origin/main)
 > git config core.sparsecheckout # timeout=10
 > git checkout -f 91666e0b335cf8b863077b1a149a712049deb428 # timeout=10
Commit message: "Update test_app.py"
 > git rev-list --no-walk 91666e0b335cf8b863077b1a149a712049deb428 # timeout=10
[Pipeline] }
[Pipeline] // stage
[Pipeline] withEnv
[Pipeline] {
[Pipeline] stage
[Pipeline] { (Checkout)
[Pipeline] checkout
Selected Git installation does not exist. Using Default
The recommended git tool is: NONE
No credentials specified
 > git rev-parse --resolve-git-dir /var/jenkins_home/workspace/Final-Capstone-Pipeline/.git # timeout=10
Fetching changes from the remote Git repository
 > git config remote.origin.url https://github.com/Tharunraj-Ilayaraja/DevOps-Capstone-Project # timeout=10
Fetching upstream changes from https://github.com/Tharunraj-Ilayaraja/DevOps-Capstone-Project
 > git --version # timeout=10
 > git --version # 'git version 2.47.3'
 > git fetch --tags --force --progress -- https://github.com/Tharunraj-Ilayaraja/DevOps-Capstone-Project +refs/heads/*:refs/remotes/origin/* # timeout=10
 > git rev-parse refs/remotes/origin/main^{commit} # timeout=10
Checking out Revision 91666e0b335cf8b863077b1a149a712049deb428 (refs/remotes/origin/main)
 > git config core.sparsecheckout # timeout=10
 > git checkout -f 91666e0b335cf8b863077b1a149a712049deb428 # timeout=10
Commit message: "Update test_app.py"
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Setup)
[Pipeline] sh
+ python3 -m venv .venv
+ .venv/bin/pip install -r requirements.txt
Requirement already satisfied: flask in ./.venv/lib/python3.13/site-packages (from -r requirements.txt (line 1)) (3.1.3)
Requirement already satisfied: blinker>=1.9.0 in ./.venv/lib/python3.13/site-packages (from flask->-r requirements.txt (line 1)) (1.9.0)
Requirement already satisfied: click>=8.1.3 in ./.venv/lib/python3.13/site-packages (from flask->-r requirements.txt (line 1)) (8.5.1)
Requirement already satisfied: itsdangerous>=2.2.0 in ./.venv/lib/python3.13/site-packages (from flask->-r requirements.txt (line 1)) (2.2.0)
Requirement already satisfied: jinja2>=3.1.2 in ./.venv/lib/python3.13/site-packages (from flask->-r requirements.txt (line 1)) (3.1.6)
Requirement already satisfied: markupsafe>=2.1.1 in ./.venv/lib/python3.13/site-packages (from flask->-r requirements.txt (line 1)) (3.0.4)
Requirement already satisfied: werkzeug>=3.1.0 in ./.venv/lib/python3.13/site-packages (from flask->-r requirements.txt (line 1)) (3.1.9)
+ .venv/bin/pip install pytest
Requirement already satisfied: pytest in ./.venv/lib/python3.13/site-packages (9.2.0)
Requirement already satisfied: iniconfig>=2 in ./.venv/lib/python3.13/site-packages (from pytest) (2.3.1)
Requirement already satisfied: packaging>=24 in ./.venv/lib/python3.13/site-packages (from pytest) (26.4)
Requirement already satisfied: pluggy<2,>=1.6 in ./.venv/lib/python3.13/site-packages (from pytest) (1.7.0)
Requirement already satisfied: pygments>=2.15 in ./.venv/lib/python3.13/site-packages (from pytest) (2.21.1)
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Test)
[Pipeline] sh
+ .venv/bin/pytest test_app.py -v
============================= test session starts ==============================
platform linux -- Python 3.13.5, pytest-9.2.0, pluggy-1.7.0 -- /var/jenkins_home/workspace/Final-Capstone-Pipeline/.venv/bin/python3
cachedir: .pytest_cache
rootdir: /var/jenkins_home/workspace/Final-Capstone-Pipeline
collecting ... collected 1 item

test_app.py::test_home_route PASSED                                      [100%]

============================== 1 passed in 0.18s ===============================
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Deploy)
[Pipeline] sh
+ [ -f flask.pid ]
+ cat flask.pid
+ kill 2274
+ mkdir -p /var/jenkins_home/workspace/Final-Capstone-Pipeline/runtime-data
+ export DATA_DIR=/var/jenkins_home/workspace/Final-Capstone-Pipeline/runtime-data
+ export JENKINS_NODE_COOKIE=dontKillMe
+ echo 2487
+ nohup .venv/bin/flask --app app run --host=0.0.0.0 --port=5001
[Pipeline] }
[Pipeline] // stage
[Pipeline] stage
[Pipeline] { (Verify)
[Pipeline] sh
+ sleep 3
+ curl http://localhost:5001
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
100    41  100    41    0     0  11024      0 --:--:-- --:--:-- --:--:-- 13666
Welcome to Python Application! Visits: 3
+ echo 5
[Pipeline] archiveArtifacts
Archiving artifacts
[Pipeline] }
[Pipeline] // stage
[Pipeline] }
[Pipeline] // withEnv
[Pipeline] }
[Pipeline] // node
[Pipeline] End of Pipeline
Finished: SUCCESS

```

## Screenshots
<img width="1897" height="998" alt="image" src="https://github.com/user-attachments/assets/f815c3fe-81e8-44be-8a27-f24bb201c83d" />
<img width="1900" height="950" alt="image" src="https://github.com/user-attachments/assets/2bfa4938-e0e8-477f-bfdf-460a483f1a16" />
<img width="1912" height="985" alt="image" src="https://github.com/user-attachments/assets/b87451cf-260d-4120-8ac2-179bacbfbbbb" />
<img width="1105" height="102" alt="image" src="https://github.com/user-attachments/assets/19f7b284-0e8f-44d7-aef7-2de9d6a4418d" />













 











