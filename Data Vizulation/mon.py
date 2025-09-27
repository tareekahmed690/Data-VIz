import seaborn as sae 
import matplotlib.pylab as mp 
a=['tarek','ahmed','ragab','mahmoud']
z=[1,2,3,4,]
sae.set(style='darkgrid')
sae.barplot(x=a,y=z,palette=['teal','cyan','black','red'])
mp.title("walid",fontsize=20)
mp.xlabel("tarek",fontsize=20)
mp.ylabel("ahmed",fontsize=20)
mp.grid(True)
mp.show()