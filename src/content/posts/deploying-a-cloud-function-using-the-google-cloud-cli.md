---
title: "Deploying a Cloud Function using the Google Cloud CLI"
description: "A tutorial for deploying a cloud function from your laptop"
pubDate: 2022-10-27
category: "data-engineering"
tags: ["cloud-computing", "gcp"]
heroImage: "/images/posts/deploying-a-cloud-function-using-the-google-cloud-cli/hero-image-9.png"
draft: false
---
This is a short tutorial explaining how to deploy a cloud function using the google cloud CLI. 

## Set up Google Cloud CLI on your laptop

A prerequisite for this is that you have installed gcloud on your local machine. Check out [this blog post](/how-to-set-up-google-cloud-cli/) that walks you through that process! 

## Deploying a Cloud Function using the Google Cloud CLI

  * First, let’s create a folder for this. Create a folder called “gcloud”. I’m using vscode for this walk-through but you can use your preferred text editor.

![](/images/posts/deploying-a-cloud-function-using-the-google-cloud-cli/image-5.png)

  * Next, add a python script called “main.py”. A cloud function needs to have main.py in order for it to work. It’s the main file that the cloud function executes. A function parameter “request” is needed for HTTP triggered cloud functions.

![](/images/posts/deploying-a-cloud-function-using-the-google-cloud-cli/image-7.png)

Here’s the snippets you can copy and paste: 

```python def gcloud_test_function(request): return 'This is my test function!' ``` 

  * And you’ll type the following in the command line / terminal to deploy your cloud function. Please note that you configure each parameter differently depending on your needs. Go to [this documentation](https://cloud.google.com/functions/docs/deploy#gcloud_1) for more information on that!

```plain gcloud functions deploy my-test-function \ \--gen2 \ \--region=us-central1 \ \--runtime=python39 \ \--entry-point=gcloud_test_function \ \--trigger-http ``` 

  * You might asked to enable the API if you’ve never created a cloud function before (you might’ve enabled already in GCP). After enabling that and run the above command, your function will be deployed! This is what I see in the command line / terminal: 

![](/images/posts/deploying-a-cloud-function-using-the-google-cloud-cli/image-8.png)

  * Lastly, let’s make sure your cloud function has been successfully deployed. Go to [cloud functions](https://cloud.google.com/functions) in your google cloud console. You should see your cloud function deployed. 

![](/images/posts/deploying-a-cloud-function-using-the-google-cloud-cli/image-9.png)

That’s it! You’ve successfully deployed a cloud function from your local machine. 

References:

  * [google cloud documentation](https://cloud.google.com/functions/docs/deploy#gcloud_1)
