# TechShare - Group 4
Hello Everyone , this is group 4 - Brain Underflow's techshare presentation github repo. You can access the all the resources here. 
Cloudflare R2 tutorial guide:
[https://www.figma.com/proto/DmoCsC4ivJcOD5mZ6wliVI/web-s-all-interactived-out?node-id=152-117&t=AeoWomN0Q91kJXrr-0&scaling=contain&content-scaling=fixed&page-id=78%3A388&starting-point-node-id=152%3A117]

Note:
There are 4 methods to access your R2 bucket in this tutorial , we only tried 2 methods and it worked well for us , feel free to use the other methods as well.
For this techshare presentation and also for our project we used S3-compatible SDKs and the dashboard UI provided by cloudlfare

### IMPORTANT : Make sure you turn of the public access url for the bucket if you dont want your videos be publicly available to the internet (in most of the cases it shouldnt.)

## ENV FILE

Before running your flask application , make sure you have these secrets stored in the env file
* R2_ACCOUNT_ID
* R2_API_TOKEN
* R2_ACCESS_KEY_ID
* R2_SECRET_ACCESS_KEY
* R2_BUCKET_NAME

Where to find these keys?
It is mentioned in the tutorial linked above

For other methods, visit the link: [https://developers.cloudflare.com/r2/get-started/]

x
