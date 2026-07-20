---
title: "A Complete Guide to Git Integration in Power BI"
description: "A game changing feature came out this year. It’s the native Git integration in Power BI. It’s the feature that so many Power BI professionals have been waiting for. Previously, we still had a solution for implementing..."
pubDate: 2023-10-24
category: "data-engineering"
tags: ["power-bi"]
heroImage: "/images/posts/a-complete-guide-to-git-integration-in-power-bi/hero-image-32.png"
draft: false
---
![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-32.png)[image source (modified)](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-azdo)

A game changing feature came out this year. It’s the native Git integration in Power BI. It’s the feature that so many Power BI professionals have been waiting for. 

Previously, we still had a solution for implementing version control in Power BI, thanks to open source tools such as [pbi-tools](https://pbi.tools/). But it was not easy to implement a version control solution, especially for those who aren’t as technical. Because you first had to find another tool that might potentially do what you want and learn it well enough to implement it. I myself didn’t even give it try even though I’ve worked with Git for quite a while at this point.

The exciting news is that with this new Git integration feature, the process of setting up version control became much simpler. And I’ll walk you through step-by-step, exactly what you need to get started with Git integration in Power BI. So, you’ll be all set after going through this tutorial. 

The followings will be covered:

  1. Set up a Git repository in Azure DevOps (Azure Repos)
  2. Authenticate Azure Repos on your local machine
  3. Create a Power BI report and save it as PBIP (Power BI Project) locally in Git
  4. Save and push changes to Azure Repos
  5. Create a premium workspace and enable Git integration
  6. Commit, push, and merge on-going changes

## Prerequisite

  * Basic knowledge of version control and Git
  * Installation of Git on your machine
  * Power BI premium or Fabric license
  * Azure DevOps account (first 5 users are free for Azure Repos)

***Note that I’m using a windows VM running on a Mac machine for this tutorial***

## 1\. Set up a Git repository in Azure DevOps (Azure Repos)

1\. Go to <https://dev.azure.com> and choose your organization for the project.

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image.png)

2\. Add the project name and click “Create”.

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-1.png)

## 2\. Authenticate Azure Repos on Your Machine

1\. Open up your terminal or VSCode. If you’re using VSCode, jump to “Steps for VSCode“. In your terminal, create a new folder and navigate to it. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-4.png)

Now, we want to initialize Git and add a remote repo, which is what you just created in Azure DevOps. 

3\. Go back to your Azure DevOps project. Click on “Repos” on the navigation pane found on the left side of the screen. We’ll need the credentials to connect this Azure DevOps repository to your machine. Click on “Generate Git Credentials” and copy the password and keep it somewhere for now. The password changes every time you click on it, so just be aware. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-2.png)

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-3.png)

4\. Also, copy the URL of your remote repository. Technically, you could use either “HTTPS” or “SSH”. But setting up SSH on your machine is more complex and for another post. In this tutorial, we’ll use “HTTPS”. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-5.png)

5\. Go back to your terminal. Initialize Git and add a remote repository. Use _**git init**_ and _**git remote add`<shortname> <url>`**_. You’ll be asked to enter the password when you’re trying this for the first time. That’s when you type in the password you just copied a minute ago in step 3.

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-6.png)

By this point, you’re ready to start adding files in this folder for version control! 

On the side note, you can combine the steps of initializing git and adding the remote repository by using _**git clone <URL>**_. You’ll still get asked to type in the password on your first try though. 

### Steps for VSCode: 

1\. In your Azure DevOps project, click on “Clone in VS Code”. That will take you to VSCode. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-7.png)

2\. Create a new folder as you’re prompted. And select it as the repository destination.

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-8.png) ![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-9.png)

## Create a Power BI Report and Save It as PBIP (Power BI Project)

I’m using a Power BI report or data model that contains Contoso dataset. You can use whatever you have. Let’s open that up and save as PBIP in our project folder. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/ATJAIHYJSgEAAAAASUVORK5CYII)

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/Screenshot-2023-10-23-at-9.47.01-AM.png)

Your files saved in the folder:

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-13.png)

## Save and Push Changes to Azure Repos

Now that we have our Power BI report saved in PBIP format that’s version control-able, we can commit and push our changes to Azure Repos. If you’re using VSCode, jump straight to “Steps for VSCode“.

1\. Save and commit changes

Git commands:

  * _**git status**_ (check tracked and untracked files)
  * _**git add <your files>**_ (add files to track)
  * **_git commit -m <your comment>_** (commit the tracked files with a comment)

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/Screenshot-2023-10-23-at-9.51.04-AM.png)

2\. Pushing changes to the remote Azure Repo. 

_**git push**_ does the job, but when pushing the changes for the first time, you’d need to specify where you’re pushing them to. Use _**git push –set-upstream version_control_demo main**_

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-15.png)

3\. Head over to Azure DevOps, notice your files are uploaded successfully. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-16.png)

By this point, you’ve successfully implemented version control in Power BI. But Git integration in Power BI goes one step further by automatically syncing these files in your workspace. 

### Steps for VSCode

With VSCode, you can see changes, commit and push changes just with clicks, no code needed. Basically, you can do everything as you click around. 

What you need to do in this case are the followings:

  * Switch to the source control tab. You should see all the changes. 
  * “Commit” changes.
  * “Push” changes.

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-31.png)

After you committed your changes, go back to Azure DevOps/Repos and make sure files new appeared. 

## Create a Premium Workspace and Enable Git Integration

1\. Head over to [app.powerbi.com](https://app.powerbi.com) and create a workspace. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-10.png)

2\. Make sure you fill out the name and choose premium or fabric capacity under “Advanced”. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-11.png)

3\. Once you created the workspace, go to workspace settings and configure your Azure DevOps/Azure Repos.

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-18.png)

4\. After you clicking on “Connect and sync”, the workspace starts syncing your files that exist in your Azure DevOps/Repos. When it’s completed, you’ll see your Power BI files right in the workspace. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-19.png)

Once you configured the Git integration in your workspace, all the changes made to the main branch will take effect in the workspace. 

## Commit, Push, and Merge On-Going Changes

Let’s see how collaborations between multiple developers can happen with this new Git integration. You typically don’t work on the main branch because that’s where all the accepted changes are made. What you do is to create your own branch per feature/project per team member. 

That way, when you push your changes, you can have the process where your team or peers review and merge the changes to the main branch. Only after that, your changes can take effect in your target workspace. 

1\. Create your own branch.

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-20.png)

2\. Let’s add a bar chart to the report. After saving the change, you’ll see the untracked file in git. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-21.png)

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-22.png)

Since you added a reporting element, a file in your PBIP responsible for that has been changed. 

3\. Now, let’s commit the change and push it to Azure DevOps/Repos.

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-23.png)

Here, I made a simple mistake of using only _**git push**_ , where I needed to still add _**–set-upstream version_control_demo some_feature**_ portion since this is my first time pushing changes from my branch. It doesn’t yet know where to push the changes to.

Let’s type in the correct git command: 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-24.png)

4\. Let’s head over to Azure DevOps/Repos and see the change. Notice you now have a little pop up that prompts you to create a pull request. A pull request is where you request to merge your change into the main branch. Typically, your team reviews it and confirm the merge, but in this case, we’re doing this all by ourselves. To proceed further, click on “Create a pull request”:

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-25.png)

5\. You’re now brought to “Pull request” tab. You can see the overview of your pull request, as well as what changes were made to which files. You can even add reviewers and tags. 

Overview:

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-26.png)

Files:

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-28.png)

Commits:

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-29.png)

Click on “Create” to proceed. 

6\. Here we are at the approval stage. Just like the step above, you can check changes made, commits, etc. If you’re a reviewer, and the change looks good, then you click on “Approve”. You have other options such as “Approve with suggestions” and “Reject”. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/Screenshot-2023-10-23-at-1.10.53-PM.png)

7\. Now, the change is ready to be merged. Click on “Complete” and then “Complete merge”.

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/Screenshot-2023-10-23-at-1.12.34-PM.png) ![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/Screenshot-2023-10-23-at-1.12.56-PM.png)

8\. Go to your workspace and notice there is a pending change. Click on “Update all”. 

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/Screenshot-2023-10-23-at-1.13.54-PM.png)

9\. Finally, you go to your report, and see the change. 

***Note that you need to refresh your dataset first. Because what you’re doing with this Git integration is the deployment of the metadata***

![](/images/posts/a-complete-guide-to-git-integration-in-power-bi/image-30.png)

## Summary

After doing all the steps above, you should have your QA process to move your reporting solution from Dev, Test, to Prod workspace with deployment pipeline. Git integration + deployment pipeline gives you a seamless BI project workflow. 

Hope you were able to see how impactful this new Git integration feature is and are ready to use it in your project. Especially, in teams where multiple developers work on the same Power BI project, the benefit of this Git integration feature is tremendous. PBIP (Power BI project) in itself is a great feature, but also being able to version control and integrate it natively in your workspace steps up your workflow! 

P.S. I work as an independent consultant and help companies implement Power BI solutions. Feel free to DM me on [Lin](https://www.linkedin.com/in/yukikakegawa/)[kedIn](https://www.linkedin.com/in/yukikakegawa/) or email at yuki@stuffbyyuki.com if your team needs help with Git integration in Power BI. 

## References

  * <https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-azdo>

  * <https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-git>

  * <https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes>
