# pt3-machinelearninghardware

pics or it didn't happen:
<img width="3024" height="4032" alt="IMG_5071" src="https://github.com/user-attachments/assets/cf721c08-8803-476a-9a42-e00f0e7071aa" />
<img width="3024" height="4032" alt="IMG_5070" src="https://github.com/user-attachments/assets/b67bbbe7-1f20-40c1-8f4e-6cc35ff37a2c" />


this was the script given in class that we used to make the model. 
https://colab.research.google.com/drive/1KFuv3KXt7o8sJW2YBWD3knXA1OAOuPrz?usp=sharing.

From part 2, we changed the command responder to have only the one new cmd. Changed the kCategoryCount, added hi_morris, changed the ksliceCount to 99, boosted the tensor arena size a little bit, and changed the model and length.

The data was given to us to use by Prof. Guan.

Rerunning training and conversion steps:
From any data collected singularly in the correct format, the given colab has it's own method to clean the data into a universal standard. Next, you go through the steps on the colab and then choose your end model in the format you desire making sure to check the model metadata.json for compatibility with current use. 

To build/upload the arduino project, all you need to do is clone the git repo and import it into arduino by selecting the .ino file present in the cloned directory. 


E. Short Write-Up regarding what you learned.
I learned how long it takes to process the data and how costly that can be at scale. In our case, we had a cloud gpu that was very fast, but that may not be the case in the future with possibly more scarcity of computing resources. I learned configuration can be as difficult as programming, data collecting, or extraction, as I probably struggled most with that aspect of the project. I also think that it probably takes a lot of skill and creativity to make a ML project that is small enough in scale for an individual to design and enact it, and also useful in it's function.

