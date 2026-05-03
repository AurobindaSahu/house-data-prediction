step - 1 : We need to install the Docker Desktop

step - 2 : We need to create a Dockerfile for guidelines
        1 : Install the python
            We will give the python image with version
        2 : We will create a folder
        3 : We will Copy all the files
            at a time or one by one
        4 : We will install the requirements.txt
        5 : Last we will write how to run command

step - 3 : open Docker Desktop
        Skip email
        if you get wsl error
        run below commandin CMD

        wsl --update
        wsl --set-defalut-version 2
        wsl --version

Step - 4 : In your CMD first go to your CWD
            docker build -t <container-name> .

        It will run all the command 5-10mins

Step - 5 : If image succesfully available we can check
            in cmd type
            docker images(then we can able to see california_app_fast_api)

step - 6 : docker run -p 8000:8000 <container-name>

step - 7 : http://127.0.0.1:8000/<function-name>