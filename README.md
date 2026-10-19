# TechShare - Group 4
Hello Everyone , this is group 4 - Brain Underflow's techshare presentaion github repo. You can access the all the resources here. 
Cloudflare R2 tutorial guide:
https://developers.cloudflare.com/r2/get-started/

Note:
There are 4 methods to access your R2 bucket in this tutorial , we only tried 2 methods and it worked well for us , feel free to use the other methods as well.
For this techshare presentation and also for our project we used S3-compatible SDKs and the dashboard UI provided by cloudlfare

### IMPORTANT : Make sure u turn of the public access url for the bucket if you dont want your videos be pubclicly available to the internet (in most of the cases it shouldnt.)

## ENV FILE

Before running your flask application , make sure you have these secrets stored in the env file
* R2_ACCOUNT_ID
* R2_API_TOKEN
*R2_ACCESS_KEY_ID
* R2_SECRET_ACCESS_KEY
* R2_BUCKET_NAME

Where to find these keys?
It is mentioned in the tutorial linked above

