This folder contains files related to work in Applied 1.

Testing an ice cream machine

There are 4 flavours: Vanilla Chocolate Strawberry Bubblegum
There are 4 topping options: Sprinkles Chocolate Both None
There are 2 Receptacle options: Cone Cup

exception: for bubblegum flavour selection, a ice cream in a cone without topping

Behaviour: single ice cream flavour, topping options, and receptacle options can be chose. There is a cancel button available to return to the main page.

Things to be tested/ bugs:
1) multi-selection: 
    if user select more than one flavour, how will the machine perform, will it crash, if chose strawberry and chocolate, only return strawberry.
    if chose sprinkles and chocolate, it will set the flavour to vanilla.

2) selection: 
    check whether the flavour selection, topping selection and receptacle selection work well, such as the ice cream dispense is the one user chose. 

3) reverse selection:
    chose cone but cup returned, chose cup but cone returned.

3) out of order: 
    if the chosen option run out, how will the machine notify the user.

4) cancel button:
    check whether the cancel button return to the main page and cancel the previous selection.

5) power and recovery: 
    how will the machine respond after restart unexpectedly.

Sample answer provided:
1) Flavour:
bubblegum: ice cream in a cone weithout topping
vanilla: return the vanilla flavour
choc or strawberry: it will return choc only

2) Topping
Sprinkles: return sprinkles
choc: return choc
both: it will set the flavour to valnilla and topping to both
none: return topping to none

3) Receptacle:
Cone: return cup
Cup: return cone

What have I learnt:
I learn how to use GIT
I learn what is software quality, software testing

What is quality, use exp to explain:

What is competitng quality attrubutes? How to prioritse between them

reliability or performance

3. can you think of any exp where a product has overcorrected on quality

4. Think of a software you use regularly. what annoys you about it?
user interface

5. What are some processes you could use to help imporove the quality of some software you are building.
