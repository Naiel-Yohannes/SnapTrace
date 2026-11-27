SnapTrace is a platform that is used to collect evidnce of what happend, you could say it is like an authomated crime scene photographer for linux servers.
The python script i wrote is used to capture a snapshoot of what is occuring when we run the script, then this script returns information in a json format.
This json file is then sent to the backend where it gets analyzed and stored.
Then the frontend dashboard allows us to see every stored evidence and it provides us with an LLM that can help us read and analyze the logs.

The problem this platform solve is that normally when we are working on digital forensics and incident response we analyze what happend using logs and running a commands to investigate what happend and the connection that they have and this can be repetative and timewasting, what this platform solves is, instead of doing all of those things manually why not have a dashboard that can show us snapshoot of what happend at an interval of time so that the investigator can see realted events that occured at once, 

The exact pieces of info it should gather i think are, who is looged in, who tried to authenticate in to the server, what processes they run.

What the disk should look like is there is a folder "snapshots" and then there are subfolders with timespamp on them.

When a command fails to run the python scritp should skip that command but still record what command failed and save it to the evidence file and the rest of the commands are excuted and their outputs are saved as evidence as well
