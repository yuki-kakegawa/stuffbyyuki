---
title: "How to Set up Google Cloud CLI"
description: "Learn how to set up google cloud CLI on your laptop"
pubDate: 2022-10-27
category: "data-engineering"
tags: ["cloud-computing", "gcp"]
heroImage: "/images/posts/how-to-set-up-google-cloud-cli/hero-carbon.png"
draft: false
---
This is a step by step tutorial for setting up Google Cloud CLI on your laptop. I’m using a Mac machine, so this tutorial is focused on going through the setup for Mac. 

## Install the latest gcloud CLI version

  * Make sure you have supported version of Python, which is 3.5 to 3.9 (10/27/2022). 
  * Go to [this website](https://cloud.google.com/sdk/docs/install-sdk) to install gcloud CLI on your machine. Choose the OS of your laptop.

![](/images/posts/how-to-set-up-google-cloud-cli/image.png)

  * Extract the file on your home directory. 

![](/images/posts/how-to-set-up-google-cloud-cli/image-1.png)

  * Initialize the gcloud CLI, open your terminal and type the following: 

```Bash gcloud init ``` 

  * You’ll be asked to configure things like project ID and emails associated with your GCP account/project.

![](/images/posts/how-to-set-up-google-cloud-cli/image-2.png)

  * Now that you’ve installed gcloud CLI, you will make sure by typing the following:

```plaintext gcloud --help ``` 

And that’s it! You configured google cloud CLI on your local machine. 

If you want to double check that you can actually do stuff from my local machine for GCP, check out [this blog post](/deploying-a-cloud-function-using-the-google-cloud-cli/) that talks about deploying a simple cloud function from a local machine to GCP. 

References:

  * [Quick start install SDK by google cloud](https://cloud.google.com/sdk/docs/install-sdk)
