#importing necessary libraries
from __future__ import division
from tkinter import *

from sympy import *
import math
import decimal

import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2TkAgg
from matplotlib.figure import Figure
import numpy as np 

#dictionary of initial constant values
a = {'A':17.8,
     'S0':0,
     'P0':30,
     'Dw':0,
     'K': 863,
     'Tc':31.8,
     'Tp':34.6,
     'IE':0.5,
     't1':6.28,
     't2':25.5,
     't3':273,
     't4':1.79,
     't5':1.75,
     't6':1.11,
     't7':0.191,
     't8':42.3,
     't9':9.06,
     't10':-0.0156,
     't11':-0.00286,
     't12':33.6,
     't13':-0.0138,
     't14':68.3,
     't15':2.10,
     't16':1.30,
     't17':1.42,
     't18':0.68,
     'n1':0,
     'n2':0,
     'n3':0,
     'n4':0,
     'n5':0,
     'n6':0,
     'n7':0,
     'ageref':35,
     'pmaref':1860,
     'wgtref':70.0,
     'heightref':1.7,
     'sexref':1}

#dictionary of patient values
b = {'PO2':100,
     'Fr':20,
     'Vco2':0.25,
     'Vdanat':0.12,
     'Valvratio':0.3,
     'R':5,
     'PEEPi':0,
     'Cl':0.075,
     'Ccw':0.125,
     'opiates':1,
     'wgt':75,
     'age':23,
     'pma':1244,
     'sex':1, #if sex = 1 patient is male
     'height':1.76,
     'Na':0.139,
     'Kpot':0.0043,
     'Chl':0.105,
     'Ca':0.0012,
     'Mg':0.00085,
     'Pi':0.0012,
     'Alb':4.5}

#dictionary of control values
c = {'PSV':7,
     'PAVfactor':0.5,
     'time':0,
     'doserate1':0,
     'dosetime1':0,
     'tinf1':0,
     'doserate2':0,
     'dosetime2':0,
     'tinf2':0,
     'doserate3':0,
     'dosetime3':0,
     'tinf3':0,
     'doserate4':0,
     'dosetime4':0,
     'tinf4':0,
     'doserate5':0,
     'dosetime5':0,
     'tinf5':0}

#updating patient values function
def updateb(PO2,Fr,Vco2,Vdanat,Valvratio,R,PEEPi,Cl,Ccw,opiates,wgt,age,pma,sex,height,Na,Kpot,Chl,Ca,Mg,Pi,Alb):
    b.update({'PO2':float(PO2)})
    b.update({'Fr':float(Fr)})
    b.update({'Vco2':float(Vco2)})
    b.update({'Vdanat':float(Vdanat)})
    b.update({'Valvratio':float(Valvratio)})
    b.update({'R':float(R)})
    b.update({'PEEPi':float(PEEPi)})
    b.update({'Cl':float(Cl)})
    b.update({'Ccw':float(Ccw)})
    b.update({'opiates':float(opiates)})
    b.update({'wgt':float(wgt)})
    b.update({'age':float(age)})
    b.update({'pma':float(pma)})
    b.update({'sex':float(sex)})
    b.update({'height':float(height)})
    b.update({'Na':float(Na)})
    b.update({'Kpot':float(Kpot)})
    b.update({'Chl':float(Chl)})
    b.update({'Ca':float(Ca)})
    b.update({'Mg':float(Mg)})
    b.update({'Pi':float(Pi)})
    b.update({'Alb':float(Alb)})

#updating control values function
def updatec(PSV,PAVfactor,time,doserate1,dosetime1,tinf1,doserate2,dosetime2,tinf2,doserate3,dosetime3,tinf3,doserate4,dosetime4,tinf4,doserate5,dosetime5,tinf5):
    c.update({'PSV':float(PSV)})
    c.update({'PAVfactor':float(PAVfactor)})
    c.update({'time':float(time)})
    c.update({'doserate1':float(doserate1)})
    c.update({'dosetime1':float(dosetime1)})
    c.update({'tinf1':float(tinf1)})
    c.update({'doserate2':float(doserate2)})
    c.update({'dosetime2':float(dosetime2)})
    c.update({'tinf2':float(tinf2)})
    c.update({'doserate3':float(doserate3)})
    c.update({'dosetime3':float(dosetime3)})
    c.update({'tinf3':float(tinf3)})
    c.update({'doserate4':float(doserate4)})
    c.update({'dosetime4':float(dosetime4)})
    c.update({'tinf4':float(tinf4)})
    c.update({'doserate5':float(doserate5)})
    c.update({'dosetime5':float(dosetime5)})
    c.update({'tinf5':float(tinf5)})    

def to_precision(x,p):
    """
    returns a string representation of x formatted with a precision of p

    Based on the webkit javascript implementation taken from here:
    https://code.google.com/p/webkit-mirror/source/browse/JavaScriptCore/kjs/number_object.cpp
    http://randlet.com/blog/python-significant-figures-format/
    """

    x = float(x)

    if x == 0.:
        return "0." + "0"*(p-1)

    out = []

    if x < 0:
        out.append("-")
        x = -x

    e = int(math.log10(x))
    tens = math.pow(10, e - p + 1)
    n = math.floor(x/tens)

    if n < math.pow(10, p - 1):
        e = e -1
        tens = math.pow(10, e - p+1)
        n = math.floor(x / tens)

    if abs((n + 1.) * tens - x) <= abs(n * tens -x):
        n = n + 1

    if n >= math.pow(10,p):
        n = n / 10.
        e = e + 1

    m = "%.*g" % (p, n)

    if e < -2 or e >= p:
        out.append(m[0])
        if p > 1:
            out.append(".")
            out.extend(m[1:p])
        out.append('e')
        if e > 0:
            out.append("+")
        out.append(str(e))
    elif e == (p -1):
        out.append(m)
    elif e >= 0:
        out.append(m[:e+1])
        if e+1 < len(m):
            out.append(".")
            out.extend(m[e+1:])
    else:
        out.append("0.")
        out.extend(["0"]*-(e+1))
        out.append(m)

    return "".join(out)

#functions for the pharmacokinetic model
def fageing(x,age,ageref):
    result = exp(x*(age-ageref))
    return result

def fsigmoid(x,e50,lam):
    result = x**lam/(x**lam+e50**lam)
    return result

def fcentral(x):
    result = fsigmoid(x,a.get('t12'),1)
    return result

def fclmaturation(x):
    result = fsigmoid(x,a.get('t8'),a.get('t9'))
    return result

def fq3maturation(x):
    pmacalc = x*52+40
    result = fsigmoid(pmacalc,a.get('t14'),1)
    return result

def fopiates(x,opiates,age):
    if opiates == 1:
        result = exp(x*age)
    if opiates != 1:
        result = 1
    return result

def bmi(weight,height):
    result = weight/height**2
    return result

def falsallami(sex,age,height,weight):
    if sex == 1: 
        result = (0.88+(1-0.88)/(1+(age/13.4)**(-12.7)))*(9270*weight/(6680+216*bmi(weight,height)))
    if sex == 0:
        result = (1.11+(1-1.11)/(1+(age/13.4)**(-1.1)))*(9270*weight/(8780+244*bmi(weight,height)))
    return result

def pharmamodel(sex,age,pma,weight,height,opiates):
    v1arterial = a.get('t1')*(fcentral(weight)/fcentral(a.get('wgtref')))*exp(a.get('n1'))
    v1venous = v1arterial*(1+a.get('t17')*(1-fcentral(weight)))

    v2 = a.get('t2')*(weight/a.get('wgtref'))*fageing(a.get('t10'),age,a.get('ageref'))*exp(a.get('n2'))

    v3 = a.get('t3')*(falsallami(sex,age,height,weight)/falsallami(a.get('sexref'),a.get('ageref'),a.get('heightref'),a.get('wgtref')))*fopiates(a.get('t13'),opiates,age)*exp(a.get('n3'))

    if sex == 1:
        cl = a.get('t4')*((weight/a.get('wgtref'))**0.75)*(fclmaturation(pma)/fclmaturation(a.get('pmaref')))*fopiates(a.get('t11'),opiates,age)*exp(a.get('n4'))
    if sex == 0:
        cl = a.get('t15')*((weight/a.get('wgtref'))**0.75)*(fclmaturation(pma)/fclmaturation(a.get('pmaref')))*fopiates(a.get('t11'),opiates,age)*exp(a.get('n4'))

    q2arterial = a.get('t5')*((v2/a.get('t2'))**0.75)*(1+a.get('t16')*(1-fq3maturation(age)))*exp(a.get('n5'))
    q2venous = q2arterial*a.get('t18')

    q3 = a.get('t6')*((v3/a.get('t3'))**0.75)*(fq3maturation(age)/fq3maturation(a.get('ageref')))*exp(a.get('n6'))

    return v1venous, v2, v3, cl, q2venous, q3

def threecompvar(v1,v2,v3,cl,q2,q3):
    a0 = (cl*q2*q3)/(v1*v2*v3)
    a1 = (cl*q3)/(v1*v3) + (q2*q3)/(v2*v3) + (q2*q3)/(v2*v1) + (cl*q2)/(v1*v2) + (q3*q2)/(v3*v1)
    a2 = cl/v1 + q2/v1 + q3/v1 + q2/v2 + q3/v3
    p = a1 - ((a2)**2)/3
    q = (2*(a2)**3)/27 - (a1*a2)/3 + a0
    r1 = (-((p**3)/27))**0.5
    r2 = 2*(r1)**(1/3)
    psi = math.acos(-q/(2*r1))/3
    alpha = -(math.cos(psi)*r2-a2/3)
    beta = -(math.cos(psi+2*pi/3)*r2 - a2/3)
    gamma = -(math.cos(psi+4*pi/3)*r2 - a2/3)

    return a0, a1, a2, p, q, r1, r2, psi, alpha, beta, gamma

def infusionsingle(a0,a1,a2,p,q,r1,r2,psi,alpha,beta,gamma,doserate,Tinf,t,td,wgt,v1,v2,v3,cl,q2,q3):
    A = (1/v1)*(q2/v2-alpha)*(q3/v3-alpha)/((alpha-beta)*(beta-gamma))
    B = (1/v1)*(q2/v2-beta)*(q3/v3-beta)/((beta-alpha)*(beta-gamma))
    C = (1/v1)*(q2/v2-gamma)*(q3/v3-gamma)/((gamma-beta)*(gamma-alpha))

    if (t-td) <= Tinf: 
        concen = (doserate*wgt)*((A*(1-exp(-alpha*(t-td)))/alpha)+(B*(1-exp(-beta*(t-td)))/beta)+(C*(1-exp(-gamma*(t-td)))/gamma))/1000
    if (t-td) > Tinf:
        concen = (doserate*wgt)*((A*((1-exp(-alpha*Tinf))*exp(-alpha*(t-td-Tinf)))/alpha)+(B*((1-exp(-beta*Tinf))*exp(-beta*(t-td-Tinf)))/beta)+(C*((1-exp(-gamma*Tinf))*exp(-gamma*(t-td-Tinf)))/gamma))/1000

    return concen #units of mcg/mL if D has units of mcg, time in min 

def infusionmulti(a0,a1,a2,p,q,r1,r2,psi,alpha,beta,gamma,wgt,v1,v2,v3,cl,q2,q3,t,doserate1,Tinf1,td1,doserate2,Tinf2,td2,doserate3,Tinf3,td3,doserate4,Tinf4,td4,doserate5,Tinf5,td5):
    A = (1/v1)*(q2/v2-alpha)*(q3/v3-alpha)/((alpha-beta)*(beta-gamma))
    B = (1/v1)*(q2/v2-beta)*(q3/v3-beta)/((beta-alpha)*(beta-gamma))
    C = (1/v1)*(q2/v2-gamma)*(q3/v3-gamma)/((gamma-beta)*(gamma-alpha))
    
    concen = 0
    
    if (doserate1 == 0 and doserate2 == 0 and doserate3 == 0 and doserate4 == 0 and doserate5 == 0):
        concen = 0 
        
    if (doserate1 != 0 and doserate2 == 0 and doserate3 == 0 and doserate4 == 0 and doserate5 == 0):
        if (t-td1) <= 0:
            concen = 0
        if ((t-td1) <= Tinf1) and ((t-td1) > 0): 
            concen = (doserate1*wgt)*((A*(1-exp(-alpha*(t-td1)))/alpha)+(B*(1-exp(-beta*(t-td1)))/beta)+(C*(1-exp(-gamma*(t-td1)))/gamma))/1000
        if (t-td1) > Tinf1:
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000
            
    if (doserate1 != 0 and doserate2 != 0 and doserate3 == 0 and doserate4 == 0 and doserate5 ==0): 
        if ((t-td2) <= Tinf2) and ((t-td2) > 0): 
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*(1-exp(-alpha*(t-td2)))/alpha)+(B*(1-exp(-beta*(t-td2)))/beta)+(C*(1-exp(-gamma*(t-td2)))/gamma))/1000
        if (t-td2) > Tinf2:
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000
        if (t-td2) <= 0: 
            concen = (doserate1*wgt)*((A*(1-exp(-alpha*(t-td1)))/alpha)+(B*(1-exp(-beta*(t-td1)))/beta)+(C*(1-exp(-gamma*(t-td1)))/gamma))/1000   
        if (t-td1) <= 0:
            concen = 0 
            
    if (doserate1 != 0 and doserate2 != 0 and doserate3 != 0 and doserate4 == 0 and doserate5 == 0): 
        if ((t-td3) <= Tinf3) and ((t-td3) > 0): 
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000 \
            + (doserate3*wgt)*((A*(1-exp(-alpha*(t-td3)))/alpha)+(B*(1-exp(-beta*(t-td3)))/beta)+(C*(1-exp(-gamma*(t-td3)))/gamma))/1000
        if (t-td3) > Tinf3: 
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000 \
            + (doserate3*wgt)*((A*((1-exp(-alpha*Tinf3))*exp(-alpha*(t-td3-Tinf3)))/alpha)+(B*((1-exp(-beta*Tinf3))*exp(-beta*(t-td3-Tinf3)))/beta)+(C*((1-exp(-gamma*Tinf3))*exp(-gamma*(t-td3-Tinf3)))/gamma))/1000
        if (t-td3) <= 0:
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*(1-exp(-alpha*(t-td2)))/alpha)+(B*(1-exp(-beta*(t-td2)))/beta)+(C*(1-exp(-gamma*(t-td2)))/gamma))/1000
        if (t-td2) <= 0: 
            concen = (doserate1*wgt)*((A*(1-exp(-alpha*(t-td1)))/alpha)+(B*(1-exp(-beta*(t-td1)))/beta)+(C*(1-exp(-gamma*(t-td1)))/gamma))/1000   
        if (t-td1) <= 0:
            concen = 0           
            
    if (doserate1 != 0 and doserate2 != 0 and doserate3 != 0 and doserate4 != 0 and doserate5 == 0):
        if ((t-td4) <= Tinf4) and ((t-td4) > 0):
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000 \
            + (doserate3*wgt)*((A*((1-exp(-alpha*Tinf3))*exp(-alpha*(t-td3-Tinf3)))/alpha)+(B*((1-exp(-beta*Tinf3))*exp(-beta*(t-td3-Tinf3)))/beta)+(C*((1-exp(-gamma*Tinf3))*exp(-gamma*(t-td3-Tinf3)))/gamma))/1000 \
            + (doserate4*wgt)*((A*(1-exp(-alpha*(t-td4)))/alpha)+(B*(1-exp(-beta*(t-td4)))/beta)+(C*(1-exp(-gamma*(t-td4)))/gamma))/1000
        if (t-td4) > Tinf4: 
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000 \
            + (doserate3*wgt)*((A*((1-exp(-alpha*Tinf3))*exp(-alpha*(t-td3-Tinf3)))/alpha)+(B*((1-exp(-beta*Tinf3))*exp(-beta*(t-td3-Tinf3)))/beta)+(C*((1-exp(-gamma*Tinf3))*exp(-gamma*(t-td3-Tinf3)))/gamma))/1000 \
            + (doserate4*wgt)*((A*((1-exp(-alpha*Tinf4))*exp(-alpha*(t-td4-Tinf4)))/alpha)+(B*((1-exp(-beta*Tinf4))*exp(-beta*(t-td4-Tinf4)))/beta)+(C*((1-exp(-gamma*Tinf4))*exp(-gamma*(t-td4-Tinf4)))/gamma))/1000
        if (t-td4) <= 0:
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000 \
            + (doserate3*wgt)*((A*(1-exp(-alpha*(t-td3)))/alpha)+(B*(1-exp(-beta*(t-td3)))/beta)+(C*(1-exp(-gamma*(t-td3)))/gamma))/1000
        if (t-td3) <= 0:
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*(1-exp(-alpha*(t-td2)))/alpha)+(B*(1-exp(-beta*(t-td2)))/beta)+(C*(1-exp(-gamma*(t-td2)))/gamma))/1000
        if (t-td2) <= 0: 
            concen = (doserate1*wgt)*((A*(1-exp(-alpha*(t-td1)))/alpha)+(B*(1-exp(-beta*(t-td1)))/beta)+(C*(1-exp(-gamma*(t-td1)))/gamma))/1000   
        if (t-td1) <= 0:
            concen = 0         
        
    if (doserate1 != 0 and doserate2 != 0 and doserate3 != 0 and doserate4 != 0 and doserate5 != 0):
        if ((t-td5) <= Tinf5) and ((t-td5) > 0):
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000 \
            + (doserate3*wgt)*((A*((1-exp(-alpha*Tinf3))*exp(-alpha*(t-td3-Tinf3)))/alpha)+(B*((1-exp(-beta*Tinf3))*exp(-beta*(t-td3-Tinf3)))/beta)+(C*((1-exp(-gamma*Tinf3))*exp(-gamma*(t-td3-Tinf3)))/gamma))/1000 \
            + (doserate4*wgt)*((A*((1-exp(-alpha*Tinf4))*exp(-alpha*(t-td4-Tinf4)))/alpha)+(B*((1-exp(-beta*Tinf4))*exp(-beta*(t-td4-Tinf4)))/beta)+(C*((1-exp(-gamma*Tinf4))*exp(-gamma*(t-td4-Tinf4)))/gamma))/1000 \
            + (doserate5*wgt)*((A*(1-exp(-alpha*(t-td5)))/alpha)+(B*(1-exp(-beta*(t-td5)))/beta)+(C*(1-exp(-gamma*(t-td5)))/gamma))/1000
        if (t-td5) > Tinf5: 
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000 \
            + (doserate3*wgt)*((A*((1-exp(-alpha*Tinf3))*exp(-alpha*(t-td3-Tinf3)))/alpha)+(B*((1-exp(-beta*Tinf3))*exp(-beta*(t-td3-Tinf3)))/beta)+(C*((1-exp(-gamma*Tinf3))*exp(-gamma*(t-td3-Tinf3)))/gamma))/1000 \
            + (doserate4*wgt)*((A*((1-exp(-alpha*Tinf4))*exp(-alpha*(t-td4-Tinf4)))/alpha)+(B*((1-exp(-beta*Tinf4))*exp(-beta*(t-td4-Tinf4)))/beta)+(C*((1-exp(-gamma*Tinf4))*exp(-gamma*(t-td4-Tinf4)))/gamma))/1000 \
            + (doserate5*wgt)*((A*((1-exp(-alpha*Tinf5))*exp(-alpha*(t-td5-Tinf5)))/alpha)+(B*((1-exp(-beta*Tinf5))*exp(-beta*(t-td5-Tinf5)))/beta)+(C*((1-exp(-gamma*Tinf5))*exp(-gamma*(t-td5-Tinf5)))/gamma))/1000
        if (t-td5) <= 0:
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000 \
            + (doserate3*wgt)*((A*((1-exp(-alpha*Tinf3))*exp(-alpha*(t-td3-Tinf3)))/alpha)+(B*((1-exp(-beta*Tinf3))*exp(-beta*(t-td3-Tinf3)))/beta)+(C*((1-exp(-gamma*Tinf3))*exp(-gamma*(t-td3-Tinf3)))/gamma))/1000 \
            + (doserate4*wgt)*((A*(1-exp(-alpha*(t-td4)))/alpha)+(B*(1-exp(-beta*(t-td4)))/beta)+(C*(1-exp(-gamma*(t-td4)))/gamma))/1000
        if (t-td4) <= 0:
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*((1-exp(-alpha*Tinf2))*exp(-alpha*(t-td2-Tinf2)))/alpha)+(B*((1-exp(-beta*Tinf2))*exp(-beta*(t-td2-Tinf2)))/beta)+(C*((1-exp(-gamma*Tinf2))*exp(-gamma*(t-td2-Tinf2)))/gamma))/1000 \
            + (doserate3*wgt)*((A*(1-exp(-alpha*(t-td3)))/alpha)+(B*(1-exp(-beta*(t-td3)))/beta)+(C*(1-exp(-gamma*(t-td3)))/gamma))/1000
        if (t-td3) <= 0:
            concen = (doserate1*wgt)*((A*((1-exp(-alpha*Tinf1))*exp(-alpha*(t-td1-Tinf1)))/alpha)+(B*((1-exp(-beta*Tinf1))*exp(-beta*(t-td1-Tinf1)))/beta)+(C*((1-exp(-gamma*Tinf1))*exp(-gamma*(t-td1-Tinf1)))/gamma))/1000 \
            + (doserate2*wgt)*((A*(1-exp(-alpha*(t-td2)))/alpha)+(B*(1-exp(-beta*(t-td2)))/beta)+(C*(1-exp(-gamma*(t-td2)))/gamma))/1000
        if (t-td2) <= 0: 
            concen = (doserate1*wgt)*((A*(1-exp(-alpha*(t-td1)))/alpha)+(B*(1-exp(-beta*(t-td1)))/beta)+(C*(1-exp(-gamma*(t-td1)))/gamma))/1000   
        if (t-td1) <= 0:
            concen = 0  
            
    return concen #units of mcg/mL for D having units of mcg/min/kg, time in min

#defining global variables
setnone = lambda x: [None for _ in range(x)]
cpropnum, pco2num, vetotnum, slope_noPSV, inter_noPSV, slope_PSV, inter_PSV = setnone(7) 

def modelcalc(a,b,c,mode): #mode = 0 means in PSV, 1 means in PAV
    varresult = pharmamodel(b.get('sex'),b.get('age'),b.get('pma'),b.get('wgt'),b.get('height'),b.get('opiates'))
    v1 = varresult[0]
    v2 = varresult[1]
    v3 = varresult[2]
    cl = varresult[3]
    q2 = varresult[4]
    q3 = varresult[5]
    
    tcv = threecompvar(v1,v2,v3,cl,q2,q3)
    a0 = tcv[0]
    a1 = tcv[1]
    a2 = tcv[2]
    p = tcv[3]
    q = tcv[4]
    r1 = tcv[5]
    r2 = tcv[6]
    psi = tcv[7]
    alpha = tcv[8]
    beta = tcv[9]
    gamma = tcv[10]
    
    cprop = infusionmulti(a0,a1,a2,p,q,r1,r2,psi,alpha,beta,gamma,b.get('wgt'),v1,v2,v3,cl,q2,q3,c.get('time'),c.get('doserate1'),c.get('tinf1'),c.get('dosetime1'),c.get('doserate2'),c.get('tinf2'),c.get('dosetime2'),c.get('doserate3'),c.get('tinf3'),c.get('dosetime3'),c.get('doserate4'),c.get('tinf4'),c.get('dosetime4'),c.get('doserate5'),c.get('tinf5'),c.get('dosetime5'))
    
    global cpropnum, pco2num, vetotnum, ventmode, psvsuccess
    
    if mode == 0:     
        ventmode = 'PSV'
        psvsuccess = 0
        #symbols used in calculations
        pco2 = Symbol('pco2')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        #when h+ > tp, h+ > tc
        f1 = 1.0589*(-0.4692*cprop+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = c.get('PSV')*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((c.get('PSV')/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
        
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*18
      
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cprop+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = c.get('PSV')*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((c.get('PSV')/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
        
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*pco2/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*18
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cprop+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = c.get('PSV')*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((c.get('PSV')/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
        
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*pco2/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*18
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
    
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
    
        f12 = c.get('PSV')*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((c.get('PSV')/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
    
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
    
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*pco2/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*18
    
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4
        
        #if flow threshold fails
        if all(v == 0 for v in max_soln):
            psvsuccess = 1
            vth_normval = 0.2
            
            f1 = 1.0589*(-0.4692*cprop+1.4919) - sc
            f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
            f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
            f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
            f5 = dc+dp+a.get('Dw')-vept
            f6 = vtmin*b.get('Fr')-vemin
            f7 = (c.get('PSV')-vth_normval*b.get('R'))/(e)-vtmin
            f8 = vemin + vept - vetot
            f9 = vetot/b.get('Fr')-vtot
            f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
            
            f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
            
            f12 = vept/b.get('Fr')-vtpt
            f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
            f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
            
            f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
            f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
            
            try:
                sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
            except:
                sol1 = [0]*16
            
            #when h+ > tp, h+ < tc
            f1 = 1.0589*(-0.4692*cprop+1.4919) - sc
            f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
            f3 = dc
            f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
            f5 = dc+dp+a.get('Dw')-vept
            f6 = vtmin*b.get('Fr')-vemin
            f7 = (c.get('PSV')-vth_normval*b.get('R'))/(e)-vtmin
            f8 = vemin + vept - vetot
            f9 = vetot/b.get('Fr')-vtot
            f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
            
            f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
            
            f12 = vept/b.get('Fr')-vtpt
            f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
            f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
            
            f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
            f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
            
            try:
                sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
            except:
                sol2 = [0]*16
            
            #when h+ < tp, h+ > tc
            f1 = 1.0589*(-0.4692*cprop+1.4919) - sc
            f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
            f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
            f4 = dp
            f5 = dc+dp+a.get('Dw')-vept
            f6 = vtmin*b.get('Fr')-vemin
            f7 = (c.get('PSV')-vth_normval*b.get('R'))/(e)-vtmin
            f8 = vemin + vept - vetot
            f9 = vetot/b.get('Fr')-vtot
            f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
            
            f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
            
            f12 = vept/b.get('Fr')-vtpt
            f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
            f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
            
            f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
            f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
            
            try:
                sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
            except:
                sol3 = [0]*16
            
            #when h+ < tc and h+ < tp
            f1 = sc
            f2 = sp
            f3 = dc
            f4 = dp
            f5 = dc+dp+a.get('Dw')-vept
            f6 = vtmin*b.get('Fr')-vemin
            f7 = (c.get('PSV')-vth_normval*b.get('R'))/(e)-vtmin
            f8 = vemin + vept - vetot
            f9 = vetot/b.get('Fr')-vtot
            f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
            
            f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
            
            f12 = vept/b.get('Fr')-vtpt
            f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
            f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
            
            f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
            f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
            
            try:
                sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
            except:
                sol4 = [0]*16
            
            if sol1[2]>=0 and sol1[3]>=0:    
                max_soln = sol1
            elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
                max_soln = sol2
            elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
                max_soln = sol3
            else:
                max_soln = sol4            
            
            max_soln_l = [i for i in max_soln]
        
            max_soln_l.insert(10, vth_normval)
            max_soln_l.insert(12, 0.3)
            max_soln = max_soln_l
            
        #calculating pl and pes######
        #############################
        #############################
        f1 = max_soln[8]*(1/b.get('Cl')) - plstat
        f2 = max_soln[11] - max_soln[8]*(1/b.get('Ccw')) - pes

        sol_pl_pes = nsolve([f1,f2],[plstat,pes],[8,10])
        
        if sol_pl_pes[1] < 0:
            pes_act = 0
        else:
            pes_act = (-1)*sol_pl_pes[1] 
            
        f3 = paw - pes_act - pldyn
        f4 = c.get('PSV') - paw
        
        sol_pldyn = nsolve([f3,f4],[pldyn,paw],[3,5]) 
        
        #calculating pH##############
        #############################
        #############################
        
        f1 = 10**(-ph) - max_soln[17]
        sol_ph = nsolve(f1,ph,7.4)
        
        #calculating Vt/predicted weight###
        ###################################
        ###################################
        vtweightratio = max_soln[8]*1000/(4.5*(1-b.get('sex')) + 45.5 + 2.3*(b.get('height')*39.3701 - 60))
        
        cpropnum = cprop
        pco2num = max_soln[6]
        vetotnum = max_soln[7]      
        
        cpropf = decimal.Decimal(str(cprop)).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        sc = decimal.Decimal(str(max_soln[0])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        sp = decimal.Decimal(str(max_soln[1])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        dc = decimal.Decimal(str(max_soln[2])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        dp = decimal.Decimal(str(max_soln[3])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        vept = decimal.Decimal(str(max_soln[4])).quantize(decimal.Decimal('0.1'),rounding='ROUND_HALF_UP')
        vemin = decimal.Decimal(str(max_soln[5])).quantize(decimal.Decimal('0.1'),rounding='ROUND_HALF_UP')     
        pco2 = decimal.Decimal(str(max_soln[6])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        vetot = decimal.Decimal(str(max_soln[7])).quantize(decimal.Decimal('0.1'),rounding='ROUND_HALF_UP')
        vtot = decimal.Decimal(str(max_soln[8])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        vtmin = decimal.Decimal(str(max_soln[9])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        vth = decimal.Decimal(str(max_soln[10])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        pmus = decimal.Decimal(str(max_soln[11])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        tmax = decimal.Decimal(str(max_soln[12])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        e = decimal.Decimal(str(max_soln[13])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        ti = decimal.Decimal(str(max_soln[14])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        vtpt = decimal.Decimal(str(max_soln[15])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        #hplus = decimal.Decimal(str(max_soln[17])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        plstat = decimal.Decimal(str(sol_pl_pes[0])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        pes = decimal.Decimal(str(pes_act)).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        pldyn = decimal.Decimal(str(sol_pldyn[0])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        ph = decimal.Decimal(str(sol_ph)).quantize(decimal.Decimal('0.01'),rounding='ROUND_HALF_UP')
        vtpwratio = decimal.Decimal(str(vtweightratio)).quantize(decimal.Decimal('0.01'),rounding='ROUND_HALF_UP')
        paw = decimal.Decimal(str(sol_pldyn[1])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        #cpropf = to_precision(cprop,4)
        #sc = to_precision(max_soln[0],4)
        #sp = to_precision(max_soln[1],4)
        #dc = to_precision(max_soln[2],4)
        #dp = to_precision(max_soln[3],4)
        #vept = to_precision(max_soln[4],2)
        #vemin = to_precision(max_soln[5],2)     
        #pco2 = to_precision(max_soln[6],1)
        #vetot = to_precision(max_soln[7],2)
        #vtot = to_precision(max_soln[8],4)
        #vtmin = to_precision(max_soln[9],4)
        #vth = to_precision(max_soln[10],4)
        #pmus = to_precision(max_soln[11],1)
        #tmax = to_precision(max_soln[12],4)
        #e = to_precision(max_soln[13],4)
        #ti = to_precision(max_soln[14],4)
        #vtpt = to_precision(max_soln[15],4)
        hplus = to_precision(max_soln[17],4)
        #plstat = to_precision(sol_pl_pes[0],1)
        #pes = to_precision(pes_act,1)
        #pldyn = to_precision(sol_pldyn[0],1)
        #ph = to_precision(sol_ph,3)
    
    if mode == 1:
        ventmode = 'PAV'
        #symbols used in calculations
        pco2 = Symbol('pco2')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        #when h+ > tp, h+ > tc
        f1 = 1.0589*(-0.4692*cprop+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PAVfactor')/(1-c.get('PAVfactor')))*vtpt-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*16
        
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cprop+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PAVfactor')/(1-c.get('PAVfactor')))*vtpt-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*16
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cprop+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PAVfactor')/(1-c.get('PAVfactor')))*vtpt-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*16
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PAVfactor')/(1-c.get('PAVfactor')))*vtpt-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*16
        
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4
        
        #calculating pl and pes######
        #############################
        #############################
        
        f1 = max_soln[8]*(1/b.get('Cl')) - plstat
        f2 = max_soln[10] - max_soln[8]*(1/b.get('Ccw')) - pes
        
        sol_pl_pes = nsolve([f1,f2],[plstat,pes],[8,10])
        
        if sol_pl_pes[1] < 0:
            pes_act = 0
        else:
            pes_act = (-1)*sol_pl_pes[1] 
            
        f3 = paw - pes_act - pldyn
        f4 = max_soln[9]*max_soln[11] - paw
        
        sol_pldyn = nsolve([f3,f4],[pldyn,paw],[3,5])         
        
        #calculating pH##############
        #############################
        #############################
        
        f1 = 10**(-ph) - max_soln[15]
        sol_ph = nsolve(f1,ph,7.4)
        
        #calculating Vt/predicted weight###
        ###################################
        ###################################
        vtweightratio = max_soln[8]*1000/(4.5*(1-b.get('sex')) + 45.5 + 2.3*(b.get('height')*39.3701 - 60))
        
        cpropnum = cprop
        pco2num = max_soln[6]
        vetotnum = max_soln[7]
        
        cpropf = decimal.Decimal(str(cprop)).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        sc = decimal.Decimal(str(max_soln[0])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        sp = decimal.Decimal(str(max_soln[1])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        dc = decimal.Decimal(str(max_soln[2])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        dp = decimal.Decimal(str(max_soln[3])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        vept = decimal.Decimal(str(max_soln[4])).quantize(decimal.Decimal('0.1'),rounding='ROUND_HALF_UP')
        vemin = decimal.Decimal(str(max_soln[5])).quantize(decimal.Decimal('0.1'),rounding='ROUND_HALF_UP')     
        pco2 = decimal.Decimal(str(max_soln[6])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        vetot = decimal.Decimal(str(max_soln[7])).quantize(decimal.Decimal('0.1'),rounding='ROUND_HALF_UP')
        vtot = decimal.Decimal(str(max_soln[8])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        vtmin = decimal.Decimal(str(max_soln[9])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        vth = 'N/A'
        pmus = decimal.Decimal(str(max_soln[10])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        tmax = 'N/A'
        e = decimal.Decimal(str(max_soln[11])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        ti = decimal.Decimal(str(max_soln[12])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        vtpt = decimal.Decimal(str(max_soln[13])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        #hplus = decimal.Decimal(str(max_soln[15])).quantize(decimal.Decimal('0.001'),rounding='ROUND_HALF_UP')
        plstat = decimal.Decimal(str(sol_pl_pes[0])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        pes = decimal.Decimal(str(pes_act)).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        pldyn = decimal.Decimal(str(sol_pldyn[0])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        ph = decimal.Decimal(str(sol_ph)).quantize(decimal.Decimal('0.01'),rounding='ROUND_HALF_UP')
        vtpwratio = decimal.Decimal(str(vtweightratio)).quantize(decimal.Decimal('0.01'),rounding='ROUND_HALF_UP')
        paw = decimal.Decimal(str(sol_pldyn[1])).quantize(decimal.Decimal('1'),rounding='ROUND_HALF_UP')
        #cpropf = to_precision(cprop,4)
        #sc = to_precision(max_soln[0],4)
        #sp = to_precision(max_soln[1],4)
        #dc = to_precision(max_soln[2],4)
        #dp = to_precision(max_soln[3],4)
        #vept = to_precision(max_soln[4],4)
        #vemin = to_precision(max_soln[5],4)     
        #pco2 = to_precision(max_soln[6],4)
        #vetot = to_precision(max_soln[7],4)
        #vtot = to_precision(max_soln[8],4)
        #vtmin = to_precision(max_soln[9],4)
        #vth = 'N/A' 
        #pmus = to_precision(max_soln[10],4)
        #tmax = 'N/A'
        #e = to_precision(max_soln[11],4)
        #ti = to_precision(max_soln[12],4)
        #vtpt = to_precision(max_soln[13],4)
        hplus = to_precision(max_soln[15],4)
        #plstat = to_precision(sol_pl_pes[0],4)
        #pes = to_precision(sol_pl_pes[1],4)
        #pldyn = to_precision(sol_pl_pes[2],4)
        #ph = to_precision(sol_ph,4)
        
    global cpropg, scg, spg, dcg, dpg, veptg, veming, pco2g, vetotg, vtotg, vtming, vthg, pmusg, tmaxg, vtptg, hplusg, plstatg, pesg, pldyng, phg, vtpwratiog, pawg
    cpropg = cpropf
    scg = sc
    spg = sp
    dcg = dc
    dpg = dp
    veptg = vept
    veming = vemin
    pco2g = pco2
    vetotg = vetot
    vtotg = vtot 
    vtming = vtmin
    vthg = vth
    pmusg = pmus
    tmaxg = tmax
    vtptg = vtpt
    hplusg = hplus
    plstatg = plstat
    pesg = pes
    pldyng = pldyn
    phg = ph
    vtpwratiog = vtpwratio
    pawg = paw
    
    l1stat.config(text = plstatg)
    l1dyn.config(text = pldyng)
    l2.config(text = pesg)
    l3.config(text = phg)
    l4.config(text = cpropg)
    l5.config(text = pco2g)
    l6.config(text = vetotg)
    l7.config(text = vthg)
    l8.config(text = tmaxg)
    lhplus.config(text = hplusg)
    l9.config(text = scg)
    l10.config(text = spg)
    l11.config(text = dcg)
    l12.config(text = dpg)
    l13.config(text = veptg)
    l14.config(text = veming)
    l15.config(text = vtptg)
    l16.config(text = vtming)
    l17.config(text = vtotg)
    l18.config(text = pmusg)
    lvtpw.config(text = vtpwratiog)
    lpaw.config(text = pawg) 

#display previous
def prevconfig():
    l19stat.config(text = plstatg)
    l19dyn.config(text = pldyng)
    l20.config(text = pesg)
    l21.config(text = phg)
    l22.config(text = cpropg)
    l23.config(text = pco2g)
    l24.config(text = vetotg)
    l25.config(text = vthg)
    l26.config(text = tmaxg)
    lhplusprev.config(text = hplusg)
    l27.config(text = scg)
    l28.config(text = spg)
    l29.config(text = dcg)
    l30.config(text = dpg)
    l31.config(text = veptg)
    l32.config(text = veming)
    l33.config(text = vtptg)
    l34.config(text = vtming)
    l35.config(text = vtotg)
    l36.config(text = pmusg)
    lvtpwprev.config(text = vtpwratiog)
    lpawprev.config(text = pawg) 

#calculating graphing inputs
def graphingcalc(a,b,c,pco2real,vetotreal):
    def noPSV_calc(a,b,c):
        #symbols used in calculations
        pco2 = Symbol('pco2')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
            #when h+ > tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = 0*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((0/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
        
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*18
      
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = 0*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((0/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
        
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*pco2/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*18
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = 0*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((0/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
        
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*pco2/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*18
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
    
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
    
        f12 = 0*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((0/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
    
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
    
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*pco2/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*18
    
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4
    
        return max_soln[6], max_soln[7]
    
    def setPCO2_noPSVcalc(a,b,c):
        #symbols used in calculations
        #40 = Symbol('40')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        #when h+ > tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = 0*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((0/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
        
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*18
      
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = 0*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((0/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
        
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*40/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*18
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = 0*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((0/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
        
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*40/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*18
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
    
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
    
        f12 = 0*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((0/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
    
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
    
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*40/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*18
    
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4
    
        return 40, max_soln[6]  
    
    def setPCO2_PSVcalc(a,b,c):
        #symbols used in calculations
        #40 = Symbol('40')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        #when h+ > tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = c.get('PSV')*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((c.get('PSV')/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
       
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*18 
      
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = c.get('PSV')*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((c.get('PSV')/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
     
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*40/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*18
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = c.get('PSV')*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((c.get('PSV')/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
    
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*40/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*18
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
    
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
    
        f12 = c.get('PSV')*(-e*exp(-e*tmax/b.get('R'))/b.get('R') + exp(-tmax/0.15)/0.15)/(b.get('R')*(-e*b.get('R')/0.15 + 1)) + 2*pmus*ti*(e*(1 + b.get('R')*ti/e)*exp(-e*tmax/b.get('R'))/b.get('R') - 1/ti)/e
        f13 = 0.25*((c.get('PSV')/b.get('R'))*(exp(-tmax*e/b.get('R'))-exp(-tmax/0.15))/(1-b.get('R')/0.15*e) + (2*pmus/e*ti)*((1+b.get('R')/e*ti)*(1-exp(-tmax*e/b.get('R'))-tmax/ti))) - vth
    
        f14 = vept/b.get('Fr')-vtpt
        f15 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f16 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
    
        f17 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f18 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*(kc*40/hplus)/hplus - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16,f17,f18],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,vth,pmus,tmax,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,0.2,3,0.3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*18
    
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4
    
        return 40, max_soln[6]  

    
    def noPSV_calc_fail(a,b,c):
        #symbols used in calculations
        pco2 = Symbol('pco2')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        #when h+ > tp, h+ > tc
        vth_normval = 0.2
        
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*16
        
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*16
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*16
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*16
        
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4            
    
        return max_soln[6], max_soln[7]        
    
    def setPCO2_noPSVcalc_fail(a,b,c):
        #symbols used in calculations
        #40 = Symbol('40')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        vth_normval = 0.2
        
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*16
        
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*16
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*16
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (0-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*16
        
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4 
    
        return 40, max_soln[6]
    
    def setPCO2_PSVcalc_fail(a,b,c):
        #symbols used in calculations
        #40 = Symbol('40')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        #when h+ > tp, h+ > tc
        vth_normval = 0.2
        
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*16
        
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*16
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*16
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PSV')-vth_normval*b.get('R'))/(e)-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*16
        
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4 
    
        return 40, max_soln[6]        
    
    m_noPSV = Symbol('m_noPSV')
    b_noPSV = Symbol('b_noPSV')
    m_PSV = Symbol('m_PSV')
    b_PSV = Symbol('b_PSV')
    
    if psvsuccess == 0:       
        noPSVsol = linsolve([m_noPSV*noPSV_calc(a,b,c)[0] + b_noPSV - noPSV_calc(a,b,c)[1], m_noPSV*setPCO2_noPSVcalc(a,b,c)[0] + b_noPSV - setPCO2_noPSVcalc(a,b,c)[1]], (m_noPSV, b_noPSV))
        PSVsol = linsolve([m_PSV*pco2real + b_PSV - vetotreal, m_PSV*setPCO2_PSVcalc(a,b,c)[0] + b_PSV - setPCO2_PSVcalc(a,b,c)[1]], (m_PSV, b_PSV))
    if psvsuccess == 1: 
        noPSVsol = linsolve([m_noPSV*noPSV_calc_fail(a,b,c)[0] + b_noPSV - noPSV_calc_fail(a,b,c)[1], m_noPSV*setPCO2_noPSVcalc_fail(a,b,c)[0] + b_noPSV - setPCO2_noPSVcalc_fail(a,b,c)[1]], (m_noPSV, b_noPSV))
        PSVsol = linsolve([m_PSV*pco2real + b_PSV - vetotreal, m_PSV*setPCO2_PSVcalc_fail(a,b,c)[0] + b_PSV - setPCO2_PSVcalc_fail(a,b,c)[1]], (m_PSV, b_PSV))        
    
    graphresult = list(noPSVsol) + list(PSVsol)
    
    global slope_noPSV, inter_noPSV, slope_PSV, inter_PSV
    slope_noPSV = graphresult[0][0]
    inter_noPSV = graphresult[0][1]
    slope_PSV = graphresult[1][0]
    inter_PSV = graphresult[1][1]

def graphingcalcpav(a,b,c,pco2,vetot):
    def noPSV_calc(a,b,c):
        #symbols used in calculations
        pco2 = Symbol('pco2')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        #when h+ > tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*16
        
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*16
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*16
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        f10 = (a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')/vtot-b.get('Valvratio'))) - vetot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*pco2/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*pco2/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f10,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,pco2,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*16
        
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4
        
        #calculating pl and pes######
        #############################
        #############################
        
        f1 = max_soln[8]*(1/b.get('Cl')) - plstat
        f2 = max_soln[10] - max_soln[8]*(1/b.get('Ccw')) - pes
        f3 = paw - pes - pldyn
        f4 = max_soln[9]*max_soln[11] - paw
        
        sol_pl_pes = nsolve([f1,f2,f3,f4],[plstat,pes,pldyn,paw],[8,10,3,5])
        
        #calculating pH##############
        #############################
        #############################
        
        f1 = 10**(-ph) - max_soln[15]
        sol_ph = nsolve(f1,ph,7.4)
    
        return max_soln[6], max_soln[7]
    
    def setPCO2_noPSVcalc(a,b,c):
        #symbols used in calculations
        #40 = Symbol('40')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        #when h+ > tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*16
        
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*16
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*16
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*16
        
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4
        
        #calculating pl and pes######
        #############################
        #############################
        
        f1 = max_soln[7]*(1/b.get('Cl')) - plstat
        f2 = max_soln[9] - max_soln[8]*(1/b.get('Ccw')) - pes
        f3 = paw - pes - pldyn
        f4 = max_soln[8]*max_soln[11] - paw
        
        sol_pl_pes = nsolve([f1,f2,f3,f4],[plstat,pes,pldyn,paw],[8,10,3,5])
        
        #calculating pH##############
        #############################
        #############################
        
        f1 = 10**(-ph) - max_soln[14]
        sol_ph = nsolve(f1,ph,7.4)
        
        return 40, max_soln[6]  
    
    def setPCO2_PSVcalc(a,b,c):
        #symbols used in calculations
        #40 = Symbol('40')
        vetot = Symbol('vetot')
        
        sc = Symbol('sc')
        sp = Symbol('sp')
        dc = Symbol('dc')
        dp = Symbol('dp')
        vept = Symbol('vept')
        vemin = Symbol('vemin')
        vtot = Symbol('vtot')
        vtmin = Symbol('vtmin')
        
        vth = Symbol('vth')
        pmus = Symbol('pmus')
        tmax = Symbol('tmax')
        e = Symbol('e')
        ti = Symbol('ti')
        vtpt = Symbol('vtpt')
        
        pldyn = Symbol('pldyn')
        plstat = Symbol('plstat')
        paw = Symbol('paw')
        pes = Symbol('pes')
        
        ph = Symbol('ph')
        hplus = Symbol('hplus')
        sid = Symbol('sid')
        
        kw = 2.39*10**(-14)
        kc = 2.45*10**(-11)
        k3 = 1.16*10**(-10)
        k2 = 2.19*10**(-7)
        kh = 1.77*10**(-7)    
        
        #when h+ > tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PAVfactor')/(1-c.get('PAVfactor')))*vtpt-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol1 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol1 = [0]*16
        
        #when h+ > tp, h+ < tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = dc
        f4 = sp*(1000000000*hplus-a.get('Tp'))-dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PAVfactor')/(1-c.get('PAVfactor')))*vtpt-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol2 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol2 = [0]*16
        
        #when h+ < tp, h+ > tc
        f1 = 1.0589*(-0.4692*cpropnum+1.4919) - sc
        f2 = a.get('S0')+(a.get('A')/(b.get('PO2')-a.get('P0'))) - sp
        f3 = sc*(1000000000*hplus-a.get('Tc'))-dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PAVfactor')/(1-c.get('PAVfactor')))*vtpt-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol3 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol3 = [0]*16
        
        #when h+ < tc and h+ < tp
        f1 = sc
        f2 = sp
        f3 = dc
        f4 = dp
        f5 = dc+dp+a.get('Dw')-vept
        f6 = vtmin*b.get('Fr')-vemin
        f7 = (c.get('PAVfactor')/(1-c.get('PAVfactor')))*vtpt-vtmin
        f8 = vemin + vept - vetot
        f9 = vetot/b.get('Fr')-vtot
        
        f11 = 1/b.get('Ccw')+1/b.get('Cl') - e
        
        f12 = vept/b.get('Fr')-vtpt
        f13 = a.get('IE')/(1+a.get('IE'))*(60/b.get('Fr'))-ti
        f14 = vtpt/ti*b.get('R')+vtpt*(e)+b.get('PEEPi')-pmus
        
        f15 = b.get('Na')+b.get('Kpot')+b.get('Ca')+b.get('Mg')-b.get('Chl') - sid
        f16 = sid + hplus - kc*40/hplus - ((21*b.get('Alb')*10/66500)-hplus*(16*b.get('Alb')*10/66500)/(kh+hplus))-2*k3*kc*40/hplus**2 - kw/hplus - b.get('Pi')*(2-hplus/(k2+hplus))
        
        try:
            sol4 = nsolve([f1,f2,f3,f4,f5,f6,f7,f8,f9,f11,f12,f13,f14,f15,f16],[sc,sp,dc,dp,vept,vemin,vetot,vtot,vtmin,pmus,e,ti,vtpt,sid,hplus],[1,1,2,2,3,3,30,6,5,1,3,20,1,1,0,0.00000004])
        except:
            sol4 = [0]*16
        
        if sol1[2]>=0 and sol1[3]>=0:    
            max_soln = sol1
        elif sol1[2]<0 and sol1[3]>0 and sol2[3]>0:
            max_soln = sol2
        elif sol1[2]>0 and sol1[3]<0 and sol3[2]>0:
            max_soln = sol3
        else:
            max_soln = sol4
        
        #calculating pl and pes######
        #############################
        #############################
        
        f1 = max_soln[7]*(1/b.get('Cl')) - plstat
        f2 = max_soln[9] - max_soln[8]*(1/b.get('Ccw')) - pes
        f3 = paw - pes - pldyn
        f4 = max_soln[8]*max_soln[11] - paw
        
        sol_pl_pes = nsolve([f1,f2,f3,f4],[plstat,pes,pldyn,paw],[8,10,3,5])
        
        #calculating pH##############
        #############################
        #############################
        
        f1 = 10**(-ph) - max_soln[14]
        sol_ph = nsolve(f1,ph,7.4)
        
        return 40, max_soln[6]  

    m_noPSV = Symbol('m_noPSV')
    b_noPSV = Symbol('b_noPSV')
    m_PSV = Symbol('m_PSV')
    b_PSV = Symbol('b_PSV')
    
    noPSVsol = linsolve([m_noPSV*noPSV_calc(a,b,c)[0] + b_noPSV - noPSV_calc(a,b,c)[1], m_noPSV*setPCO2_noPSVcalc(a,b,c)[0] + b_noPSV - setPCO2_noPSVcalc(a,b,c)[1]], (m_noPSV, b_noPSV))
    PSVsol = linsolve([m_PSV*pco2 + b_PSV - vetot, m_PSV*setPCO2_PSVcalc(a,b,c)[0] + b_PSV - setPCO2_PSVcalc(a,b,c)[1]], (m_PSV, b_PSV))
    
    graphresult = list(noPSVsol) + list(PSVsol)
    
    global slope_noPSV, inter_noPSV, slope_PSV, inter_PSV
    slope_noPSV = graphresult[0][0]
    inter_noPSV = graphresult[0][1]
    slope_PSV = graphresult[1][0]
    inter_PSV = graphresult[1][1]   
    
#graph plotting function
#def plotgraph(a,b,c,m_noPSV,b_noPSV,m_PSV,b_PSV):
    #pco2 = Symbol('pco2')
    #vetot = Symbol('vetot')

    #eq1 = Eq((a.get('K')*b.get('Vco2'))/(pco2*(1-b.get('Vdanat')*b.get('Fr')/vetot-b.get('Valvratio'))) - vetot,0)

    ##if pco2g_comp>a.get('Tc') and pco2g_comp>a.get('Tp'):
    #eq2 = Eq(m_noPSV*pco2 + b_noPSV - vetot,0)
    #eq3 = Eq(m_PSV*pco2 + b_PSV - vetot,0)

    #plot1 = plot_implicit(eq1, (pco2,15,80), (vetot,-2,40), line_color='#0000ff', show = False, label = 'metabolic equation', legend = True)
    #plot2 = plot_implicit(eq2, (pco2,15,80), (vetot,-2,40), line_color='#FFA500', show = False, label = 'no PSV', legend = True)
    #plot3 = plot_implicit(eq3, (pco2,15,80), (vetot,-2,40), line_color='#000000', show = False, label = 'PSV', legend = True)
    
    #plot1.extend(plot2)
    #plot1.extend(plot3)
    
    #return plot1.show()

def graphingfcn(a,b,c,m_noPSV,b_noPSV,m_PSV,b_PSV,pco2point,vetotpoint):
    tplvl = Toplevel()
    tplvl.title('Graph Window')

    f = Figure(figsize=(8,6), dpi=100)
    asub = f.add_subplot(111) 
    
    pco2 = np.linspace(10,80,500)
    ve1 = (a.get('K')*b.get('Vco2')+pco2*b.get('Vdanat')*b.get('Fr'))/(pco2-b.get('Valvratio')*pco2)
    ve2 = m_noPSV*pco2 + b_noPSV
    ve3 = m_PSV*pco2 + b_PSV
    
    asub.plot(pco2, ve1, 'black', label='metabolic curve')
    asub.plot(pco2, ve2, 'r', label= 'no support')
    if ventmode == 'PSV':
        asub.plot(pco2, ve3, 'g', label= 'PSV = {} cmH2O, Cprop = {} ug/mL' .format(c.get('PSV'),cpropg))
    if ventmode == 'PAV':
        asub.plot(pco2, ve3, 'g', label= 'PAV = {}, Cprop = {} ug/mL' .format(c.get('PAVfactor'),cpropg))
    if ve2[1] != ve3[1]: 
        asub.plot([pco2point,pco2point],[vetotpoint,0],'--')
    
    asub.set_title(r'$V_{e,total} \: vs. \: P_{CO2}$')
    asub.set_xlabel(r'$P_{CO2} \: (mmHg)$')
    asub.set_ylabel(r'$V_{e,total} \: (L/min)$')
    asub.set_ylim((0, 40))
    asub.legend(numpoints=1, loc='upper left')
    
    canvas = FigureCanvasTkAgg(f, master=tplvl)
    canvas.show()
    canvas.get_tk_widget().pack(side=BOTTOM, fill=BOTH, expand=True)

    toolbar = NavigationToolbar2TkAgg(canvas, tplvl)
    toolbar.update()
    canvas._tkcanvas.pack(side=TOP, fill=BOTH, expand=True)

    dismiss = Button(tplvl, text="Dismiss", command=tplvl.destroy)
    dismiss.pack()    

#initializing tkinter 
root = Tk()
root.title("Combined Ventilation Model Calculations")

#creating tkinter variables
PO2 = StringVar()
PO2.set('100')
Fr = StringVar()
Fr.set('20')
Vco2 = StringVar()
Vco2.set('0.25')
Vdanat = StringVar()
Vdanat.set('0.12')
Valvratio = StringVar()
Valvratio.set('0.3')
R = StringVar()
R.set('5')
PEEPi = StringVar()
PEEPi.set('0')
Cl = StringVar()
Cl.set('0.075')
Ccw = StringVar()
Ccw.set('0.125')
opiates = StringVar()
opiates.set('1')
wgt = StringVar()
wgt.set('75')
age = StringVar()
age.set('23')
pma = StringVar()
pma.set('1244')
sex = StringVar()
sex.set('1')
height = StringVar()
height.set('1.76')
Na = StringVar()
Na.set('0.139')
Kpot = StringVar()
Kpot.set('0.0043')
Chl = StringVar()
Chl.set('0.105')
Ca = StringVar()
Ca.set('0.0012')
Mg = StringVar()
Mg.set('0.00085')
Pi = StringVar()
Pi.set('0.0012')
Alb = StringVar()
Alb.set('4.5')

PSV = StringVar()
PSV.set('7')
PAVfactor = StringVar()
PAVfactor.set('0.5')
time = StringVar()
time.set('0')
doserate1 = StringVar()
doserate1.set('0')
dosetime1 = StringVar()
dosetime1.set('0')
tinf1 = StringVar()
tinf1.set('0')
doserate2 = StringVar()
doserate2.set('0')
dosetime2 = StringVar()
dosetime2.set('0')
tinf2 = StringVar()
tinf2.set('0')
doserate3 = StringVar()
doserate3.set('0')
dosetime3 = StringVar()
dosetime3.set('0')
tinf3 = StringVar()
tinf3.set('0')
doserate4 = StringVar()
doserate4.set('0')
dosetime4 = StringVar()
dosetime4.set('0')
tinf4 = StringVar()
tinf4.set('0')
doserate5 = StringVar()
doserate5.set('0')
dosetime5 = StringVar()
dosetime5.set('0')
tinf5 = StringVar()
tinf5.set('0')

#setting tkinter labels
##################Patient Entry Values########################################
l37 = Label(root, text="PO2: ", fg="black")
l38 = Label(root, text="Fr: ", fg="black")
l39 = Label(root, text="Vco2: ", fg="black")
l40 = Label(root, text="Vdanat: ", fg="black")
l41 = Label(root, text="Valvratio: ", fg="black")
l42 = Label(root, text="R: ", fg="black")
l43 = Label(root, text="PEEPi: ", fg="black")
l44 = Label(root, text="Cl: ", fg="black")
l45 = Label(root, text="Ccw: ", fg="black")
#l46 = Label(root, text="Hb: ", fg="black")
#l47 = Label(root, text="BE: ", fg="black")
l48 = Label(root, text="Opiates: ", fg="black")
l49 = Label(root, text="Weight: ", fg="black")
l50 = Label(root, text="Age: ", fg="black")
l51 = Label(root, text="PMA: ", fg="black")
l52 = Label(root, text="Sex: ", fg="black")
l53 = Label(root, text="Height: ", fg="black")
l54 = Label(root, text="Sodium: ", fg="black")
l55 = Label(root, text="Potassium: ", fg="black")
l56 = Label(root, text="Chlorine: ", fg="black")
l57 = Label(root, text="Calcium: ", fg="black")
l58 = Label(root, text="Magnesium: ", fg="black")
l59 = Label(root, text="Phosphate: ", fg="black")
l60 = Label(root, text="Albumin: ", fg="black")

l37b = Label(root, text="mmHg", fg="black")
l38b = Label(root, text="breaths/min", fg="black")
l39b = Label(root, text="L/min", fg="black")
l40b = Label(root, text="L", fg="black")
l41b = Label(root, text="", fg="black")
l42b = Label(root, text="cmH2O s/L", fg="black")
l43b = Label(root, text="cmH2O", fg="black")
l44b = Label(root, text="L/cmH2O", fg="black")
l45b = Label(root, text="L/cmH2O", fg="black")
#l46b = Label(root, text="mmol/L", fg="black")
#l47b = Label(root, text="mmol/L", fg="black")
l48b = Label(root, text="1 if on", fg="black")
l49b = Label(root, text="kg", fg="black")
l50b = Label(root, text="years", fg="black")
l51b = Label(root, text="weeks", fg="black")
l52b = Label(root, text="1 if male", fg="black")
l53b = Label(root, text="meters", fg="black")
l54b = Label(root, text="mol/L", fg="black")
l55b = Label(root, text="mol/L", fg="black")
l56b = Label(root, text="mol/L", fg="black")
l57b = Label(root, text="mol/L", fg="black")
l58b = Label(root, text="mol/L", fg="black")
l59b = Label(root, text="mol/L", fg="black")
l60b = Label(root, text="g/dL", fg="black")

#tkinter entry fields
entry_37 = Entry(root, textvariable=PO2)
entry_38 = Entry(root, textvariable=Fr)
entry_39 = Entry(root, textvariable=Vco2)
entry_40 = Entry(root, textvariable=Vdanat)
entry_41 = Entry(root, textvariable=Valvratio)
entry_42 = Entry(root, textvariable=R)
entry_43 = Entry(root, textvariable=PEEPi)
entry_44 = Entry(root, textvariable=Cl)
entry_45 = Entry(root, textvariable=Ccw)
#entry_46 = Entry(root, textvariable=Hb)
#entry_47 = Entry(root, textvariable=BE)
entry_48 = Entry(root, textvariable=opiates)
entry_49 = Entry(root, textvariable=wgt)
entry_50 = Entry(root, textvariable=age)
entry_51 = Entry(root, textvariable=pma)
entry_52 = Entry(root, textvariable=sex)
entry_53 = Entry(root, textvariable=height)
entry_54 = Entry(root, textvariable=Na)
entry_55 = Entry(root, textvariable=Kpot)
entry_56 = Entry(root, textvariable=Chl)
entry_57 = Entry(root, textvariable=Ca)
entry_58 = Entry(root, textvariable=Mg)
entry_59 = Entry(root, textvariable=Pi)
entry_60 = Entry(root, textvariable=Alb)

####################Patient Entry Positions ##########################################
l37.grid(row=1, column=0)
l38.grid(row=2, column=0)
l39.grid(row=3, column=0)
l40.grid(row=4, column=0)
l41.grid(row=5, column=0)
l42.grid(row=6, column=0)
l43.grid(row=7, column=0)
l44.grid(row=8, column=0)
l45.grid(row=9, column=0)
#l46.grid(row=1, column=3)
#l47.grid(row=2, column=3)
l48.grid(row=1, column=3)
l49.grid(row=2, column=3)
l50.grid(row=3, column=3)
l51.grid(row=4, column=3)
l52.grid(row=5, column=3)
l53.grid(row=6, column=3)
l54.grid(row=1, column=6)
l55.grid(row=2, column=6)
l56.grid(row=3, column=6)
l57.grid(row=4, column=6)
l58.grid(row=5, column=6)
l59.grid(row=6, column=6)
l60.grid(row=7, column=6)

l37b.grid(row=1, column=2)
l38b.grid(row=2, column=2)
l39b.grid(row=3, column=2)
l40b.grid(row=4, column=2)
l41b.grid(row=5, column=2)
l42b.grid(row=6, column=2)
l43b.grid(row=7, column=2)
l44b.grid(row=8, column=2)
l45b.grid(row=9, column=2)
#l46b.grid(row=1, column=5)
#l47b.grid(row=2, column=5)
l48b.grid(row=1, column=5)
l49b.grid(row=2, column=5)
l50b.grid(row=3, column=5)
l51b.grid(row=4, column=5)
l52b.grid(row=5, column=5)
l53b.grid(row=6, column=5)
l54b.grid(row=1, column=8)
l55b.grid(row=2, column=8)
l56b.grid(row=3, column=8)
l57b.grid(row=4, column=8)
l58b.grid(row=5, column=8)
l59b.grid(row=6, column=8)
l60b.grid(row=7, column=8)

entry_37.grid(row=1, column=1)
entry_38.grid(row=2, column=1)
entry_39.grid(row=3, column=1)
entry_40.grid(row=4, column=1)
entry_41.grid(row=5, column=1)
entry_42.grid(row=6, column=1)
entry_43.grid(row=7, column=1)
entry_44.grid(row=8, column=1)
entry_45.grid(row=9, column=1)
#entry_46.grid(row=1, column=4)
#entry_47.grid(row=2, column=4)
entry_48.grid(row=1, column=4)
entry_49.grid(row=2, column=4)
entry_50.grid(row=3, column=4)
entry_51.grid(row=4, column=4)
entry_52.grid(row=5, column=4)
entry_53.grid(row=6, column=4)
entry_54.grid(row=1, column=7)
entry_55.grid(row=2, column=7)
entry_56.grid(row=3, column=7)
entry_57.grid(row=4, column=7)
entry_58.grid(row=5, column=7)
entry_59.grid(row=6, column=7)
entry_60.grid(row=7, column=7)

#patient values update button
but1 = Button(root, text="Save Patient Values", bg="#333333", fg="white", command=lambda :updateb(PO2.get(),Fr.get(),Vco2.get(),Vdanat.get(),Valvratio.get(),R.get(),PEEPi.get(),Cl.get(),Ccw.get(),opiates.get(),wgt.get(),age.get(),pma.get(),sex.get(),height.get(),Na.get(),Kpot.get(),Chl.get(),Ca.get(),Mg.get(),Pi.get(),Alb.get()))  
but1.grid(row=10, column=0)

###################Control Entry Values############################### 
l54 = Label(root, text="PSV: ", fg="black")
l55 = Label(root, text="PAV factor: ", fg="black")
l56 = Label(root, text="Current time ", fg="black")
l57one = Label(root, text="Time - 1st dose: ", fg="black")
l58one = Label(root, text="Dose rate - 1st dose: ", fg="black")
l59one = Label(root, text="Infusion time - 1st dose: ", fg="black")
l57two = Label(root, text="Time - 2nd dose: ", fg="black")
l58two = Label(root, text="Dose rate - 2nd dose: ", fg="black")
l59two = Label(root, text="Infusion time - 2nd dose: ", fg="black")
l57three = Label(root, text="Time - 3rd dose: ", fg="black")
l58three = Label(root, text="Dose rate - 3rd dose: ", fg="black")
l59three = Label(root, text="Infusion time - 3rd dose: ", fg="black")
l57four = Label(root, text="Time - 4th dose: ", fg="black")
l58four = Label(root, text="Dose rate - 4th dose: ", fg="black")
l59four = Label(root, text="Infusion time - 4th dose: ", fg="black")
l57five = Label(root, text="Time - 5th dose: ", fg="black")
l58five = Label(root, text="Dose rate - 5th dose: ", fg="black")
l59five = Label(root, text="Infusion time - 5th dose: ", fg="black")

l54b = Label(root, text="cmH2O", fg="black")
l55b = Label(root, text="from 0 - 1", fg="black")
l56b = Label(root, text="min", fg="black")
l57oneb = Label(root, text="min", fg="black")
l58oneb = Label(root, text="ug/kg/min", fg="black")
l59oneb = Label(root, text="min", fg="black")
l57twob = Label(root, text="min", fg="black")
l58twob = Label(root, text="ug/kg/min", fg="black")
l59twob = Label(root, text="min", fg="black")
l57threeb = Label(root, text="min", fg="black")
l58threeb = Label(root, text="ug/kg/min", fg="black")
l59threeb = Label(root, text="min", fg="black")
l57fourb = Label(root, text="min", fg="black")
l58fourb = Label(root, text="ug/kg/min", fg="black")
l59fourb = Label(root, text="min", fg="black")
l57fiveb = Label(root, text="min", fg="black")
l58fiveb = Label(root, text="ug/kg/min", fg="black")
l59fiveb = Label(root, text="min", fg="black")

entry_54 = Entry(root, textvariable=PSV)
entry_55 = Entry(root, textvariable=PAVfactor)
entry_56 = Entry(root, textvariable=time)
entry_57one = Entry(root, textvariable=dosetime1)
entry_58one = Entry(root, textvariable=doserate1)
entry_59one = Entry(root, textvariable=tinf1)
entry_57two = Entry(root, textvariable=dosetime2)
entry_58two = Entry(root, textvariable=doserate2)
entry_59two = Entry(root, textvariable=tinf2)
entry_57three = Entry(root, textvariable=dosetime3)
entry_58three = Entry(root, textvariable=doserate3)
entry_59three = Entry(root, textvariable=tinf3)
entry_57four = Entry(root, textvariable=dosetime4)
entry_58four = Entry(root, textvariable=doserate4)
entry_59four = Entry(root, textvariable=tinf4)
entry_57five = Entry(root, textvariable=dosetime5)
entry_58five = Entry(root, textvariable=doserate5)
entry_59five = Entry(root, textvariable=tinf5)


####################Control Label Positions###############################
l54.grid(row=11, column=0)
l55.grid(row=12, column=0)
l56.grid(row=13, column=0)
l57one.grid(row=14, column=0)
l58one.grid(row=15, column=0)
l59one.grid(row=16, column=0)
l57two.grid(row=11, column=3)
l58two.grid(row=12, column=3)
l59two.grid(row=13, column=3)
l57three.grid(row=14, column=3)
l58three.grid(row=15, column=3)
l59three.grid(row=16, column=3)
l57four.grid(row=11, column=6)
l58four.grid(row=12, column=6)
l59four.grid(row=13, column=6)
l57five.grid(row=14, column=6)
l58five.grid(row=15, column=6)
l59five.grid(row=16, column=6)

l54b.grid(row=11, column=2)
l55b.grid(row=12, column=2)
l56b.grid(row=13, column=2)
l57oneb.grid(row=14, column=2)
l58oneb.grid(row=15, column=2)
l59oneb.grid(row=16, column=2)
l57twob.grid(row=11, column=5)
l58twob.grid(row=12, column=5)
l59twob.grid(row=13, column=5)
l57threeb.grid(row=14, column=5)
l58threeb.grid(row=15, column=5)
l59threeb.grid(row=16, column=5)
l57fourb.grid(row=11, column=8)
l58fourb.grid(row=12, column=8)
l59fourb.grid(row=13, column=8)
l57fiveb.grid(row=14, column=8)
l58fiveb.grid(row=15, column=8)
l59fiveb.grid(row=16, column=8)

entry_54.grid(row=11, column=1)
entry_55.grid(row=12, column=1)
entry_56.grid(row=13, column=1)
entry_57one.grid(row=14, column=1)
entry_58one.grid(row=15, column=1)
entry_59one.grid(row=16, column=1)
entry_57two.grid(row=11, column=4)
entry_58two.grid(row=12, column=4)
entry_59two.grid(row=13, column=4)
entry_57three.grid(row=14, column=4)
entry_58three.grid(row=15, column=4)
entry_59three.grid(row=16, column=4)
entry_57four.grid(row=11, column=7)
entry_58four.grid(row=12, column=7)
entry_59four.grid(row=13, column=7)
entry_57five.grid(row=14, column=7)
entry_58five.grid(row=15, column=7)
entry_59five.grid(row=16, column=7)

#PSV,PAVfactor,time,doserate1,dosetime1,tinf1,doserate2,dosetime2,tinf2,doserate3,dosetime3,tinf3,doserate4,dosetime4,tinf4,doserate5,dosetime5,tinf5
#update control variables button
but2 = Button(root, text="Save Control Variables", bg="#333333", fg="white", command=lambda: updatec(PSV.get(),PAVfactor.get(),time.get(),doserate1.get(),dosetime1.get(),tinf1.get(),doserate2.get(),dosetime2.get(),tinf2.get(),doserate3.get(),dosetime3.get(),tinf3.get(),doserate4.get(),dosetime4.get(),tinf4.get(),doserate5.get(),dosetime5.get(),tinf5.get()))
but2.grid(row=17, column=0)

#####################Model Calculations################################
#calculate value button
but3 = Button(root, text="Calculate PSV Values", bg="#333333", fg="white", command=lambda: modelcalc(a,b,c,0))
but3.grid(row=19, column=0)

but3b = Button(root, text="Calculate PAV Values", bg="#333333", fg="white", command=lambda: modelcalc(a,b,c,1))
but3b.grid(row=19, column =3) 

l1stat = Label(root, text="Enter Variables", fg="black")
l1dyn = Label(root, text="Enter Variables", fg="black")
l2 = Label(root, text="Enter Variables", fg="black")
l3 = Label(root, text="Enter Variables", fg="black")
l4 = Label(root, text="Enter Variables", fg="black")
l5 = Label(root, text="Enter Variables", fg="black")
l6 = Label(root, text="Enter Variables", fg="black")
l7 = Label(root, text="Enter Variables", fg="black")
l8 = Label(root, text="Enter Variables", fg="black")
lhplus = Label(root, text="Enter Variables", fg="black")
#lfr = Label(root, text="Enter Variables", fg="black")
#additional values
l9 = Label(root, text="Enter Variables", fg="black")
l10 = Label(root, text="Enter Variables", fg="black")
l11 = Label(root, text="Enter Variables", fg="black")
l12 = Label(root, text="Enter Variables", fg="black")
l13 = Label(root, text="Enter Variables", fg="black")
l14 = Label(root, text="Enter Variables", fg="black")
l15 = Label(root, text="Enter Variables", fg="black")
l16 = Label(root, text="Enter Variables", fg="black")
l17 = Label(root, text="Enter Variables", fg="black")
l18 = Label(root, text="Enter Variables", fg="black")
lvtpw = Label(root, text = "Enter Variables", fg="black")
lpaw = Label(root, text = "Enter Variables", fg="black") 

l60stat = Label(root, text="P_l(static):", fg="black")
l60statb = Label(root, text="cmH2O", fg="black")
l60dyn = Label(root, text="P_l(dynamic):", fg="black")
l60dynb = Label(root, text="cmH2O", fg="black")
l61 = Label(root, text="P_es:", fg="black")
l61b = Label(root, text="cmH2O", fg="black")
l62 = Label(root, text="pH:", fg="black")
l63 = Label(root, text="cprop", fg="black")
l63b = Label(root, text="ug/mL", fg="black")
l64 = Label(root, text="PCO2", fg="black")
l64b = Label(root, text="mmHg", fg="black")
l65 = Label(root, text="vetot", fg="black")
l65b = Label(root, text="L/min", fg="black")
l66 = Label(root, text="vth", fg="black")
l66b = Label(root, text="L/s", fg="black")
l67 = Label(root, text="tmax", fg="black")
l67b = Label(root, text="s", fg="black")
lhpluslabel = Label(root, text="hplus", fg="black")
lhpluslabelb = Label(root, text="mol/L", fg="black")
#lfrlabel = Label(root, text="fr", fg="black")
#lfrlabelb = Label(root, text="breaths/min", fg="black")
l68 = Label(root, text="sc:", fg="black")
l68b = Label(root, text="L/min/mmHg", fg="black")
l69 = Label(root, text="sp:", fg="black")
l69b = Label(root, text="L/min/mmHg", fg="black")
l70 = Label(root, text="dc:", fg="black")
l70b = Label(root, text="L/min", fg="black")
l71 = Label(root, text="dp:", fg="black")
l71b = Label(root, text="L/min", fg="black")
l72 = Label(root, text="vept:", fg="black")
l72b = Label(root, text="L/min", fg="black")
l73 = Label(root, text="vemin:", fg="black")
l73b = Label(root, text="L/min", fg="black")
l74 = Label(root, text="vtpt:", fg="black")
l74b = Label(root, text="L", fg="black")
l75 = Label(root, text="vtmin:", fg="black")
l75b = Label(root, text="L", fg="black")
l76 = Label(root, text="vtot:", fg="black")
l76b = Label(root, text="L",fg="black")
l77 = Label(root, text="P_mus:", fg="black")
l77b = Label(root, text="cmH2O", fg="black")
lvtpwlabel = Label(root, text="vtot/pre_weight", fg="black")
lvtpwlabelb = Label(root, text="mL/kg", fg="black") 
lpawlabel = Label(root, text="P_aw", fg="black")
lpawlabelb = Label(root, text="cmH2O", fg="black") 

#######################Model Calcuation Results Positions###############################
l1stat.grid(row=21, column=1)
l1dyn.grid(row=22, column=1)
l2.grid(row=23, column=1)
l3.grid(row=27, column=1)
l4.grid(row=28, column=1)
l5.grid(row=29, column=1)
l6.grid(row=30, column=1)
l7.grid(row=31, column=1)
l8.grid(row=21, column=4)
lhplus.grid(row=31, column=4)
#lfr.grid(row=31, column=1)
l9.grid(row=22, column=4)
l10.grid(row=23, column=4)
l11.grid(row=24, column=4)
l12.grid(row=25, column=4)
l13.grid(row=26, column=4)
l14.grid(row=27, column=4)
l15.grid(row=28, column=4)
l16.grid(row=29, column=4)
l17.grid(row=30, column=4)
l18.grid(row=24, column=1)
lvtpw.grid(row=26, column=1)
lpaw.grid(row=25, column=1)

l60stat.grid(row=21, column=0)
l60statb.grid(row=21, column=2)
l60dyn.grid(row=22, column=0)
l60dynb.grid(row=22, column=2)
l61.grid(row=23, column=0)
l61b.grid(row=23, column=2)
l62.grid(row=27, column=0)
l63.grid(row=28, column=0)
l63b.grid(row=28, column=2)
l64.grid(row=29, column=0)
l64b.grid(row=29, column=2)
l65.grid(row=30, column=0)
l65b.grid(row=30, column=2)
l66.grid(row=31, column=0)
l66b.grid(row=31, column=2)
l67.grid(row=21, column=3)
l67b.grid(row=21, column=5)
lhpluslabel.grid(row=31, column=3)
lhpluslabelb.grid(row=31, column=5)
#lfrlabel.grid(row=31, column=0)
#lfrlabelb.grid(row=31, column=2)
l68.grid(row=22, column=3)
l68b.grid(row=22, column=5)
l69.grid(row=23, column=3)
l69b.grid(row=23, column=5)
l70.grid(row=24, column=3)
l70b.grid(row=24, column=5)
l71.grid(row=25, column=3)
l71b.grid(row=25, column=5)
l72.grid(row=26, column=3)
l72b.grid(row=26, column=5)
l73.grid(row=27, column=3)
l73b.grid(row=27, column=5)
l74.grid(row=28, column=3)
l74b.grid(row=28, column=5)
l75.grid(row=29, column=3)
l75b.grid(row=29, column=5)
l76.grid(row=30, column=3)
l76b.grid(row=30, column=5)
l77.grid(row=24, column=0)
l77b.grid(row=24, column=2)
lvtpwlabel.grid(row=26, column=0)
lvtpwlabelb.grid(row=26, column=2)
lpawlabel.grid(row=25, column=0)
lpawlabelb.grid(row=25, column=2)

#####################Blank Labels for Spacing ######################
label_blank1 = Label(root, textvariable="")
label_blank2 = Label(root, textvariable="")
label_blank3 = Label(root, textvariable="")
#blanks between calculated and saved
label_blank4 = Label(root, text="           ")
label_blank5 = Label(root, text="           ")
label_blank6 = Label(root, text="           ")
label_blank7 = Label(root, text="           ")
label_blank8 = Label(root, text="           ")
label_blank9 = Label(root, text="           ")
label_blank10 = Label(root, text="           ")
label_blank11 = Label(root, text="           ")
label_blank12 = Label(root, text="           ")
label_blank13 = Label(root, text="           ")
#blanks between saved and edge
label_blank14 = Label(root, text="           ")
label_blank15 = Label(root, text="           ")
label_blank16 = Label(root, text="           ")
label_blank17 = Label(root, text="           ")
label_blank18 = Label(root, text="           ")
label_blank19 = Label(root, text="           ")
label_blank20 = Label(root, text="           ")
label_blank21 = Label(root, text="           ")
label_blank22 = Label(root, text="           ")
label_blank23 = Label(root, text="           ")
label_blank24 = Label(root, text="           ")
label_blank25 = Label(root, text="           ")

label_blank1.grid(row=18)
label_blank2.grid(row=20)
label_blank3.grid(row=32)

label_blank4.grid(row=21, column=6)
label_blank5.grid(row=22, column=6)
label_blank6.grid(row=23, column=6)
label_blank7.grid(row=24, column=6)
label_blank8.grid(row=25, column=6)
label_blank9.grid(row=26, column=6)
label_blank10.grid(row=27, column=6)
label_blank11.grid(row=28, column=6)
label_blank12.grid(row=29, column=6)
label_blank13.grid(row=30, column=6)
label_blank24.grid(row=31, column=6)
label_blank14.grid(row=21, column=13)
label_blank15.grid(row=22, column=13)
label_blank16.grid(row=23, column=13)
label_blank17.grid(row=24, column=13)
label_blank18.grid(row=25, column=13)
label_blank19.grid(row=26, column=13)
label_blank20.grid(row=27, column=13)
label_blank21.grid(row=28, column=13)
label_blank22.grid(row=29, column=13)
label_blank23.grid(row=30, column=13)
label_blank25.grid(row=31, column=13)

####################Saving Previous Values Function###################
but5 = Button(root, text="Save Calculated", bg="#333333", fg="white", command=lambda: prevconfig())
but5.grid(row=19, column=7)

l19stat = Label(root, text="Save Previous", fg="black")
l19dyn = Label(root, text="Save Previous", fg="black")
l20 = Label(root, text="Save Previous", fg="black")
l21 = Label(root, text="Save Previous", fg="black")
l22 = Label(root, text="Save Previous", fg="black")
l23 = Label(root, text="Save Previous", fg="black")
l24 = Label(root, text="Save Previous", fg="black")
l25 = Label(root, text="Save Previous", fg="black")
l26 = Label(root, text="Save Previous", fg="black")
lhplusprev = Label(root, text="Save Previous", fg="black")
#lfrprev = Label(root, text = "Save Previous", fg="black")
l27 = Label(root, text="Save Previous", fg="black")
l28 = Label(root, text="Save Previous", fg="black")
l29 = Label(root, text="Save Previous", fg="black")
l30 = Label(root, text="Save Previous", fg="black")
l31 = Label(root, text="Save Previous", fg="black")
l32 = Label(root, text="Save Previous", fg="black")
l33 = Label(root, text="Save Previous", fg="black")
l34 = Label(root, text="Save Previous", fg="black")
l35 = Label(root, text="Save Previous", fg="black")
l36 = Label(root, text="Save Previous", fg="black")
lvtpwprev = Label(root, text="Save Previous", fg="black")
lpawprev = Label(root, text="Save Previous", fg="black")

l78stat = Label(root, text="P_l(static):", fg="black")
l78statb = Label(root, text="cmH2O", fg="black")
l78dyn = Label(root, text="P_l(dynamic):", fg="black")
l78dynb =Label(root, text="cmH2O", fg="black")
l79 = Label(root, text="P_es:", fg="black")
l79b = Label(root, text="cmH2O", fg="black")
l80 = Label(root, text="pH:", fg="black")
l81 = Label(root, text="cprop", fg="black")
l81b = Label(root, text="ug/mL", fg="black")
l82 = Label(root, text="PCO2", fg="black")
l82b = Label(root, text="mmHg", fg="black")
l83 = Label(root, text="vetot", fg="black")
l83b = Label(root, text="L/min", fg="black")
l84 = Label(root, text="vth", fg="black")
l84b = Label(root, text="L/s", fg="black")
l85 = Label(root, text="tmax", fg="black")
l85b = Label(root, text="s", fg="black")
lhplusprevlabel = Label(root, text="hplus", fg="black")
lhplusprevlabelb = Label(root, text="mol/L", fg="black")
#lfrprevlabel = Label(root, text="fr", fg="black")
#lfrprevlabelb = Label(root, text="breaths/min", fg="black")
l86 = Label(root, text="sc:", fg="black")
l86b = Label(root, text="L/min/mmHg", fg="black")
l87 = Label(root, text="sp:", fg="black")
l87b = Label(root, text="L/min/mmHg", fg="black")
l88 = Label(root, text="dc:", fg="black")
l88b = Label(root, text="L/min", fg="black")
l89 = Label(root, text="dp:", fg="black")
l89b = Label(root, text="L/min", fg="black")
l90 = Label(root, text="vept:", fg="black")
l90b = Label(root, text="L/min", fg="black")
l91 = Label(root, text="vemin:", fg="black")
l91b = Label(root, text="L/min", fg="black")
l92 = Label(root, text="vtpt:", fg="black")
l92b = Label(root, text="L", fg="black")
l93 = Label(root, text="vtmin:", fg="black")
l93b = Label(root, text="L", fg="black")
l94 = Label(root, text="vtot:", fg="black")
l94b = Label(root, text="L",fg="black")
l95 = Label(root, text="P_mus:", fg="black")
l95b = Label(root, text="cmH2O", fg="black")
lvtpwprevlabel = Label(root, text="vtot/pre_weight", fg="black")
lvtpwprevlabelb = Label(root, text="mL/kg", fg="black") 
lpawprevlabel = Label(root, text="P_aw", fg="black")
lpawprevlabelb = Label(root, text="cmH2O", fg="black") 

#################Save Previous Label Positions############################
l19stat.grid(row=21, column=8)
l19dyn.grid(row=22, column=8)
l20.grid(row=23, column=8)
l21.grid(row=27, column=8)
l22.grid(row=28, column=8)
l23.grid(row=29, column=8)
l24.grid(row=30, column=8)
l25.grid(row=31, column=8)
l26.grid(row=21, column=11)
lhplusprev.grid(row=31, column=11)
#lfrprev.grid(row=31, column=8)
l27.grid(row=22, column=11)
l28.grid(row=23, column=11)
l29.grid(row=24, column=11)
l30.grid(row=25, column=11)
l31.grid(row=26, column=11)
l32.grid(row=27, column=11)
l33.grid(row=28, column=11)
l34.grid(row=29, column=11)
l35.grid(row=30, column=11)
l36.grid(row=24, column=8)
lvtpwprev.grid(row=26, column=8)
lpawprev.grid(row=25, column=8)

l78stat.grid(row=21, column=7)
l78statb.grid(row=21, column=9)
l78dyn.grid(row=22, column=7)
l78dynb.grid(row=22, column=9)
l79.grid(row=23, column=7)
l79b.grid(row=23, column=9)
l80.grid(row=27, column=7)
l81.grid(row=28, column=7)
l81b.grid(row=28, column=9)
l82.grid(row=29, column=7)
l82b.grid(row=29, column=9)
l83.grid(row=30, column=7)
l83b.grid(row=30, column=9)
l84.grid(row=31, column=7)
l84b.grid(row=31, column=9)
l85.grid(row=21, column=10)
l85b.grid(row=21, column=12)
lhplusprevlabel.grid(row=31, column=10)
lhplusprevlabelb.grid(row=31, column=12)
#lfrprevlabel.grid(row=31, column=7)
#lfrprevlabelb.grid(row=31, column=9)
l86.grid(row=22, column=10)
l86b.grid(row=22, column=12)
l87.grid(row=23, column=10)
l87b.grid(row=23, column=12)
l88.grid(row=24, column=10)
l88b.grid(row=24, column=12)
l89.grid(row=25, column=10)
l89b.grid(row=25, column=12)
l90.grid(row=26, column=10)
l90b.grid(row=26, column=12)
l91.grid(row=27, column=10)
l91b.grid(row=27, column=12)
l92.grid(row=28, column=10)
l92b.grid(row=28, column=12)
l93.grid(row=29, column=10)
l93b.grid(row=29, column=12)
l94.grid(row=30, column=10)
l94b.grid(row=30, column=12)
l95.grid(row=24, column=7)
l95b.grid(row=24, column=9)
lvtpwprevlabel.grid(row=26, column=7)
lvtpwprevlabelb.grid(row=26, column=9)
lpawprevlabel.grid(row=25, column=7)
lpawprevlabelb.grid(row=25, column=9)


but6 = Button(root, text="Generate PSV Graphing Values", bg="#333333", fg="white", command=lambda: graphingcalc(a,b,c,pco2num,vetotnum))
but6.grid(row=33, column=0)

but6b = Button(root, text="Generate PAV Graphing Values", bg="#333333", fg="white", command=lambda: graphingcalcpav(a,b,c,pco2num,vetotnum))
but6b.grid(row=33, column=3)

but7 = Button(root, text="Display Graph", bg="#333333", fg="white", command=lambda: graphingfcn(a,b,c,slope_noPSV,inter_noPSV,slope_PSV,inter_PSV,pco2g,vetotg))
but7.grid(row=34, column=0)

root.mainloop()