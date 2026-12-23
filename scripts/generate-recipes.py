# Regenerates data/recipes.json and public/recipes/*.svg.
# Usage: python3 scripts/generate-recipes.py .
import json, os, sys, html, random

out_repo = sys.argv[1]
random.seed(7)

# Each base dish has 5 variants -> 30 x 5 = 150 recipes.
# variant: (label used in title, extra ingredients [(amount, unit, name, original-text)], tags)
def ing(amount, unit, name):
    unit_txt = f" {unit}" if unit else ""
    amt = ("%g" % amount)
    return {"amount": amount, "unit": unit, "name": name, "original": f"{amt}{unit_txt} {name}".strip()}

BASES = [
  dict(t="{v} Spaghetti Pasta", cuisine="Italian", types=["main course","dinner"], mins=30, serv=4, pal=("#F6C177","#E0823D"),
       base=[ing(400,"g","spaghetti"),ing(3,"cloves","garlic"),ing(2,"tbsp","olive oil"),ing(50,"g","parmesan"),ing(1,"tsp","salt")],
       vars=[("Chicken",[ing(300,"g","chicken breast")]),("Tomato Basil",[ing(400,"g","crushed tomatoes"),ing(10,"leaves","basil")]),("Shrimp",[ing(300,"g","shrimp")]),("Mushroom",[ing(250,"g","mushrooms")]),("Spicy Garlic",[ing(1,"tsp","chili flakes")])],
       steps=["Bring a large pot of salted water to a boil and cook the spaghetti until al dente.","Warm the olive oil in a wide pan and soften the garlic for one minute.","Add the {vl} and cook until done, about 6 to 8 minutes.","Toss the drained spaghetti in the pan with a splash of pasta water.","Finish with parmesan and serve hot."]),
  dict(t="{v} Penne Pasta Bake", cuisine="Italian", types=["main course","dinner"], mins=45, serv=6, pal=("#F7A072","#C8553D"),
       base=[ing(500,"g","penne"),ing(500,"g","tomato sauce"),ing(200,"g","mozzarella"),ing(1,"","onion"),ing(1,"tsp","dried oregano")],
       vars=[("Chicken",[ing(350,"g","chicken thighs")]),("Spinach and Ricotta",[ing(200,"g","spinach"),ing(250,"g","ricotta")]),("Beef",[ing(400,"g","ground beef")]),("Roasted Vegetable",[ing(1,"","zucchini"),ing(1,"","bell pepper")]),("Four Cheese",[ing(100,"g","cheddar"),ing(50,"g","gorgonzola")])],
       steps=["Heat the oven to 200 C and boil the penne for 2 minutes less than the packet says.","Cook the onion until soft, then add the {vl}.","Stir in the tomato sauce and oregano and simmer for 10 minutes.","Mix the sauce with the penne and pour into a baking dish.","Top with mozzarella and bake for 20 minutes until bubbling."]),
  dict(t="Creamy {v} Pasta", cuisine="Italian", types=["main course","lunch"], mins=25, serv=4, pal=("#FFE8A3","#E9B949"),
       base=[ing(350,"g","fettuccine"),ing(250,"ml","cream"),ing(2,"tbsp","butter"),ing(60,"g","parmesan"),ing(2,"cloves","garlic")],
       vars=[("Chicken Alfredo",[ing(300,"g","chicken breast")]),("Lemon Garlic",[ing(1,"","lemon")]),("Pesto",[ing(4,"tbsp","basil pesto")]),("Salmon",[ing(250,"g","salmon fillet")]),("Sun-Dried Tomato",[ing(80,"g","sun-dried tomatoes")])],
       steps=["Cook the fettuccine in salted water until al dente.","Melt the butter and gently cook the garlic.","Add the {vl} and cook through.","Pour in the cream and simmer until slightly thick, then stir in the parmesan.","Toss with the pasta and serve straight away."]),
  dict(t="{v} Lasagna", cuisine="Italian", types=["main course","dinner"], mins=90, serv=8, pal=("#E76F51","#9C3D2E"),
       base=[ing(12,"sheets","lasagna sheets"),ing(700,"ml","passata"),ing(500,"ml","bechamel sauce"),ing(250,"g","mozzarella"),ing(1,"","onion")],
       vars=[("Classic Beef",[ing(600,"g","ground beef")]),("Chicken",[ing(500,"g","chicken mince")]),("Vegetable",[ing(2,"","zucchini"),ing(1,"","eggplant")]),("Spinach",[ing(300,"g","spinach")]),("Mushroom",[ing(400,"g","mushrooms")])],
       steps=["Heat the oven to 180 C.","Brown the onion with the {vl}, then add the passata and simmer for 20 minutes.","Layer sauce, lasagna sheets and bechamel in a dish, repeating three times.","Finish with bechamel and mozzarella on top.","Bake for 45 minutes and rest for 10 minutes before cutting."]),
  dict(t="{v} Mac and Cheese", cuisine="American", types=["main course","side dish"], mins=35, serv=4, pal=("#FFD166","#F4A300"),
       base=[ing(300,"g","macaroni"),ing(500,"ml","milk"),ing(200,"g","cheddar"),ing(2,"tbsp","butter"),ing(2,"tbsp","flour")],
       vars=[("Classic",[]),("Chicken",[ing(250,"g","cooked chicken")]),("Broccoli",[ing(200,"g","broccoli")]),("Spicy Jalapeno",[ing(2,"","jalapenos")]),("Baked Breadcrumb",[ing(60,"g","breadcrumbs")])],
       steps=["Boil the macaroni until just tender and drain.","Melt the butter, stir in the flour and cook for one minute.","Whisk in the milk slowly and simmer until thick.","Stir in the cheddar until smooth, then add the {vl}.","Fold in the macaroni and serve."]),
  dict(t="{v} Garden Salad", cuisine="Mediterranean", types=["salad","side dish"], mins=15, serv=2, pal=("#B7E4C7","#52B788"),
       base=[ing(1,"head","lettuce"),ing(1,"","cucumber"),ing(200,"g","cherry tomatoes"),ing(2,"tbsp","olive oil"),ing(1,"tbsp","lemon juice")],
       vars=[("Grilled Chicken",[ing(250,"g","chicken breast")]),("Feta and Olive",[ing(100,"g","feta"),ing(60,"g","olives")]),("Avocado",[ing(1,"","avocado")]),("Chickpea",[ing(400,"g","chickpeas")]),("Tuna",[ing(160,"g","canned tuna")])],
       steps=["Wash and dry the lettuce, then tear it into a large bowl.","Slice the cucumber and halve the cherry tomatoes.","Prepare the {vl} and add it to the bowl.","Whisk the olive oil and lemon juice with a pinch of salt.","Dress the salad just before serving."]),
  dict(t="{v} Caesar Salad", cuisine="American", types=["salad","lunch"], mins=20, serv=2, pal=("#D8F3DC","#74C69D"),
       base=[ing(1,"head","romaine lettuce"),ing(60,"g","parmesan"),ing(2,"cups","croutons"),ing(4,"tbsp","caesar dressing")],
       vars=[("Chicken",[ing(250,"g","chicken breast")]),("Shrimp",[ing(200,"g","shrimp")]),("Kale",[ing(150,"g","kale")]),("Salmon",[ing(200,"g","salmon fillet")]),("Classic",[])],
       steps=["Chop the romaine and put it in a large bowl.","Cook or prepare the {vl}.","Toss the lettuce with the caesar dressing.","Add the croutons and the {vl}.","Shave parmesan over the top and serve."]),
  dict(t="{v} Quinoa Salad", cuisine="Mediterranean", types=["salad","main course"], mins=25, serv=4, pal=("#E9F5DB","#87A96B"),
       base=[ing(200,"g","quinoa"),ing(1,"","red onion"),ing(1,"bunch","parsley"),ing(3,"tbsp","olive oil"),ing(1,"","lemon")],
       vars=[("Mediterranean",[ing(100,"g","feta")]),("Roasted Sweet Potato",[ing(1,"","sweet potato")]),("Black Bean",[ing(400,"g","black beans")]),("Chicken",[ing(250,"g","chicken breast")]),("Mango",[ing(1,"","mango")])],
       steps=["Rinse the quinoa and simmer in twice its volume of water for 15 minutes.","Spread the quinoa out to cool.","Finely chop the red onion and parsley.","Add the {vl} to the quinoa with the onion and parsley.","Dress with olive oil and lemon juice and season to taste."]),
  dict(t="{v} Chicken Curry", cuisine="Indian", types=["main course","dinner"], mins=40, serv=4, pal=("#F4A259","#BC4B51"),
       base=[ing(600,"g","chicken thighs"),ing(1,"","onion"),ing(2,"tbsp","curry powder"),ing(1,"tbsp","ginger garlic paste"),ing(2,"tbsp","oil")],
       vars=[("Butter",[ing(200,"ml","cream"),ing(3,"tbsp","butter")]),("Coconut",[ing(400,"ml","coconut milk")]),("Spinach",[ing(200,"g","spinach")]),("Tomato",[ing(400,"g","chopped tomatoes")]),("Karahi",[ing(2,"","green chilies"),ing(3,"","tomatoes")])],
       steps=["Heat the oil and fry the onion until golden.","Add the ginger garlic paste and curry powder and cook for one minute.","Add the chicken and brown it on all sides.","Stir in the {vl} and simmer for 20 minutes.","Serve with rice or naan."]),
  dict(t="{v} Biryani", cuisine="Pakistani", types=["main course","dinner"], mins=75, serv=6, pal=("#FFB703","#FB8500"),
       base=[ing(500,"g","basmati rice"),ing(2,"","onions"),ing(200,"g","yogurt"),ing(2,"tbsp","biryani masala"),ing(1,"pinch","saffron")],
       vars=[("Chicken",[ing(800,"g","chicken pieces")]),("Mutton",[ing(800,"g","mutton")]),("Vegetable",[ing(400,"g","mixed vegetables")]),("Prawn",[ing(500,"g","prawns")]),("Sindhi",[ing(2,"","potatoes"),ing(3,"","plums")])],
       steps=["Soak the rice for 30 minutes, then parboil it until 70 percent done.","Fry the onions until deep brown and set half aside.","Cook the {vl} with yogurt, masala and the rest of the onions until tender.","Layer the rice over the curry, top with saffron and fried onions.","Cover tightly and steam on low heat for 20 minutes."]),
  dict(t="{v} Fried Rice", cuisine="Chinese", types=["main course","lunch"], mins=20, serv=3, pal=("#FFE066","#F25F5C"),
       base=[ing(3,"cups","cooked rice"),ing(2,"","eggs"),ing(2,"tbsp","soy sauce"),ing(100,"g","peas"),ing(2,"","spring onions")],
       vars=[("Chicken",[ing(250,"g","chicken breast")]),("Egg",[]),("Shrimp",[ing(200,"g","shrimp")]),("Vegetable",[ing(1,"","carrot"),ing(100,"g","corn")]),("Pineapple",[ing(150,"g","pineapple")])],
       steps=["Heat a wok until very hot and scramble the eggs, then set aside.","Stir fry the {vl} for 3 to 4 minutes.","Add the cold rice and peas and toss for 3 minutes.","Season with soy sauce and return the eggs.","Finish with sliced spring onions."]),
  dict(t="{v} Stir Fry", cuisine="Asian", types=["main course","dinner"], mins=20, serv=3, pal=("#90BE6D","#43AA8B"),
       base=[ing(1,"","bell pepper"),ing(150,"g","broccoli"),ing(3,"tbsp","soy sauce"),ing(1,"tbsp","sesame oil"),ing(1,"tbsp","ginger")],
       vars=[("Chicken",[ing(400,"g","chicken breast")]),("Beef and Broccoli",[ing(400,"g","beef strips")]),("Tofu",[ing(400,"g","firm tofu")]),("Shrimp",[ing(300,"g","shrimp")]),("Teriyaki Vegetable",[ing(3,"tbsp","teriyaki sauce")])],
       steps=["Slice the vegetables into even strips.","Heat the sesame oil in a wok over high heat.","Sear the {vl} until browned.","Add the vegetables and ginger and stir fry for 3 minutes.","Pour in the soy sauce, toss well and serve with rice."]),
  dict(t="{v} Noodle Soup", cuisine="Asian", types=["soup","dinner"], mins=35, serv=4, pal=("#F9C74F","#F8961E"),
       base=[ing(200,"g","egg noodles"),ing(1.5,"l","stock"),ing(2,"tbsp","soy sauce"),ing(1,"thumb","ginger"),ing(2,"","bok choy")],
       vars=[("Chicken",[ing(300,"g","chicken breast")]),("Beef",[ing(300,"g","beef sirloin")]),("Miso",[ing(3,"tbsp","miso paste")]),("Spicy Ramen",[ing(1,"tbsp","chili oil")]),("Mushroom",[ing(200,"g","shiitake mushrooms")])],
       steps=["Simmer the stock with sliced ginger and soy sauce for 10 minutes.","Add the {vl} and cook until tender.","Cook the noodles separately and divide between bowls.","Add the bok choy to the broth for the last 2 minutes.","Ladle the hot broth over the noodles and serve."]),
  dict(t="{v} Soup", cuisine="European", types=["soup","starter"], mins=40, serv=4, pal=("#FCD5CE","#E5989B"),
       base=[ing(1,"","onion"),ing(2,"cloves","garlic"),ing(1,"l","vegetable stock"),ing(2,"tbsp","butter"),ing(100,"ml","cream")],
       vars=[("Roasted Tomato",[ing(1,"kg","tomatoes")]),("Butternut Squash",[ing(1,"","butternut squash")]),("Cream of Mushroom",[ing(400,"g","mushrooms")]),("Potato Leek",[ing(3,"","potatoes"),ing(2,"","leeks")]),("Carrot Ginger",[ing(6,"","carrots"),ing(1,"thumb","ginger")])],
       steps=["Melt the butter and soften the onion and garlic.","Add the {vl} and cook for 5 minutes.","Pour in the stock and simmer for 20 minutes until soft.","Blend until smooth.","Stir in the cream, season and serve."]),
  dict(t="{v}", cuisine="American", types=["soup","dinner"], mins=50, serv=6, pal=("#FFF3B0","#E09F3E"),
       base=[ing(500,"g","chicken"),ing(2,"","carrots"),ing(2,"stalks","celery"),ing(1,"","onion"),ing(1.5,"l","chicken stock")],
       vars=[("Classic Chicken Noodle Soup",[ing(150,"g","egg noodles")],"egg noodles"),("Lemon Chicken Rice Soup",[ing(100,"g","rice"),ing(1,"","lemon")],"rice and lemon juice"),("Chicken Tortilla Soup",[ing(4,"","corn tortillas")],"sliced tortillas"),("Chicken Corn Chowder",[ing(300,"g","sweet corn")],"sweet corn"),("Ginger Garlic Chicken Soup",[ing(1,"thumb","ginger")],"grated ginger")],
       steps=["Put the chicken in a pot with the stock and bring to a simmer.","Add the chopped carrots, celery and onion.","Simmer for 25 minutes, then shred the chicken.","Add the {vl} and cook for 10 more minutes.","Season and serve hot."]),
  dict(t="{v} Tacos", cuisine="Mexican", types=["main course","lunch"], mins=25, serv=4, pal=("#F6BD60","#F28482"),
       base=[ing(8,"","corn tortillas"),ing(1,"","red onion"),ing(1,"bunch","cilantro"),ing(2,"","limes"),ing(1,"tbsp","taco seasoning")],
       vars=[("Chicken",[ing(500,"g","chicken thighs")]),("Fish",[ing(400,"g","white fish")]),("Beef",[ing(500,"g","ground beef")]),("Black Bean",[ing(400,"g","black beans")]),("Shrimp",[ing(400,"g","shrimp")])],
       steps=["Season the {vl} with the taco seasoning.","Cook in a hot pan until done and slightly charred.","Warm the tortillas in a dry pan.","Fill each tortilla with the filling, onion and cilantro.","Squeeze lime over the tacos and serve."]),
  dict(t="{v} Burrito Bowl", cuisine="Mexican", types=["main course","lunch"], mins=30, serv=4, pal=("#FFCB77","#FE6D73"),
       base=[ing(2,"cups","cooked rice"),ing(400,"g","black beans"),ing(200,"g","corn"),ing(1,"","avocado"),ing(150,"g","salsa")],
       vars=[("Chicken",[ing(400,"g","chicken breast")]),("Steak",[ing(400,"g","flank steak")]),("Veggie",[ing(1,"","bell pepper")]),("Shrimp",[ing(300,"g","shrimp")]),("Pulled Pork",[ing(400,"g","pork shoulder")])],
       steps=["Cook the {vl} with cumin and paprika until done.","Warm the beans and corn.","Divide the rice between bowls.","Top with beans, corn, the {vl} and salsa.","Add sliced avocado and serve."]),
  dict(t="{v} Burger", cuisine="American", types=["main course","dinner"], mins=25, serv=4, pal=("#E9C46A","#A44A3F"),
       base=[ing(4,"","burger buns"),ing(1,"","tomato"),ing(4,"leaves","lettuce"),ing(4,"slices","cheddar"),ing(1,"","red onion")],
       vars=[("Classic Beef",[ing(600,"g","ground beef")]),("Crispy Chicken",[ing(4,"","chicken fillets")]),("Black Bean",[ing(400,"g","black beans")]),("Smash",[ing(500,"g","ground beef")]),("Mushroom Swiss",[ing(200,"g","mushrooms")])],
       steps=["Shape or prepare the {vl} into four patties.","Cook on a hot griddle for 4 minutes each side.","Add the cheddar in the last minute to melt.","Toast the buns.","Build the burgers with lettuce, tomato and onion."]),
  dict(t="{v} Pizza", cuisine="Italian", types=["main course","dinner"], mins=40, serv=4, pal=("#F4845F","#C1121F"),
       base=[ing(500,"g","pizza dough"),ing(200,"ml","pizza sauce"),ing(250,"g","mozzarella"),ing(1,"tsp","dried oregano")],
       vars=[("Margherita",[ing(10,"leaves","basil")]),("Chicken Tikka",[ing(250,"g","chicken tikka")]),("Pepperoni",[ing(100,"g","pepperoni")]),("Veggie",[ing(1,"","bell pepper"),ing(100,"g","mushrooms")]),("BBQ Chicken",[ing(250,"g","cooked chicken"),ing(4,"tbsp","bbq sauce")])],
       steps=["Heat the oven as hot as it goes, ideally 250 C.","Stretch the dough into a round on a floured tray.","Spread the sauce and scatter the mozzarella.","Add the {vl} and oregano.","Bake for 10 to 12 minutes until the crust is golden."]),
  dict(t="{v} Sandwich", cuisine="American", types=["lunch","snack"], mins=15, serv=2, pal=("#FAEDCD","#D4A373"),
       base=[ing(4,"slices","bread"),ing(2,"tbsp","mayonnaise"),ing(2,"leaves","lettuce"),ing(1,"","tomato")],
       vars=[("Grilled Chicken",[ing(200,"g","chicken breast")]),("Club",[ing(4,"slices","turkey"),ing(4,"rashers","beef bacon")]),("Egg Salad",[ing(4,"","eggs")]),("Caprese",[ing(125,"g","mozzarella"),ing(6,"leaves","basil")]),("Tuna Melt",[ing(160,"g","canned tuna"),ing(2,"slices","cheddar")])],
       steps=["Toast the bread lightly.","Prepare the {vl} filling.","Spread mayonnaise on each slice.","Layer the lettuce, tomato and filling.","Close the sandwiches, cut in half and serve."]),
  dict(t="{v} Wrap", cuisine="Mediterranean", types=["lunch","snack"], mins=15, serv=2, pal=("#CCD5AE","#8A9A5B"),
       base=[ing(2,"","large tortillas"),ing(4,"tbsp","hummus"),ing(1,"","cucumber"),ing(1,"handful","spinach")],
       vars=[("Chicken Shawarma",[ing(250,"g","chicken thighs")]),("Falafel",[ing(8,"","falafel")]),("Halloumi",[ing(200,"g","halloumi")]),("Greek Chicken",[ing(250,"g","chicken breast"),ing(60,"g","feta")]),("Veggie Hummus",[ing(1,"","carrot")])],
       steps=["Warm the tortillas in a dry pan.","Cook or warm the {vl}.","Spread hummus across each tortilla.","Add spinach, sliced cucumber and the filling.","Roll up tightly and cut in half."]),
  dict(t="{v} Omelette", cuisine="French", types=["breakfast","brunch"], mins=10, serv=1, pal=("#FFF1C1","#F2C14E"),
       base=[ing(3,"","eggs"),ing(1,"tbsp","butter"),ing(1,"pinch","salt"),ing(1,"pinch","black pepper")],
       vars=[("Cheese",[ing(40,"g","cheddar")]),("Spinach and Feta",[ing(30,"g","spinach"),ing(30,"g","feta")]),("Mushroom",[ing(60,"g","mushrooms")]),("Masala",[ing(1,"","green chili"),ing(1,"","small onion")]),("Chicken",[ing(80,"g","cooked chicken")])],
       steps=["Beat the eggs with the salt and pepper.","Melt the butter in a non-stick pan over medium heat.","Pour in the eggs and stir gently until just starting to set.","Add the {vl} to one half.","Fold the omelette over and slide onto a plate."]),
  dict(t="{v} Pancakes", cuisine="American", types=["breakfast","dessert"], mins=20, serv=4, pal=("#FFE5B4","#E3A857"),
       base=[ing(200,"g","flour"),ing(300,"ml","milk"),ing(1,"","egg"),ing(2,"tsp","baking powder"),ing(1,"tbsp","sugar")],
       vars=[("Blueberry",[ing(150,"g","blueberries")]),("Banana",[ing(2,"","bananas")]),("Chocolate Chip",[ing(80,"g","chocolate chips")]),("Classic Buttermilk",[ing(300,"ml","buttermilk")]),("Oat",[ing(100,"g","oats")])],
       steps=["Whisk the flour, baking powder and sugar in a bowl.","Beat the egg into the milk and stir into the dry mix.","Fold in the {vl}.","Cook ladles of batter on a hot buttered pan until bubbles form, then flip.","Serve warm with honey or syrup."]),
  dict(t="{v} Smoothie Bowl", cuisine="American", types=["breakfast","snack"], mins=10, serv=1, pal=("#CDB4DB","#A06CD5"),
       base=[ing(1,"","frozen banana"),ing(120,"ml","yogurt"),ing(2,"tbsp","granola"),ing(1,"tsp","honey")],
       vars=[("Berry",[ing(100,"g","mixed berries")]),("Mango",[ing(100,"g","mango")]),("Green",[ing(1,"handful","spinach")]),("Peanut Butter",[ing(1,"tbsp","peanut butter")]),("Acai",[ing(100,"g","acai puree")])],
       steps=["Add the banana, yogurt and the {vl} to a blender.","Blend until thick and smooth.","Pour into a bowl.","Top with granola.","Drizzle with honey and serve right away."]),
  dict(t="{v} Grilled Fish", cuisine="Mediterranean", types=["main course","dinner"], mins=25, serv=2, pal=("#A9DEF9","#4EA8DE"),
       base=[ing(2,"","fish fillets"),ing(2,"tbsp","olive oil"),ing(1,"","lemon"),ing(2,"cloves","garlic")],
       vars=[("Lemon Herb",[ing(1,"bunch","dill")]),("Cajun",[ing(1,"tbsp","cajun spice")]),("Garlic Butter",[ing(2,"tbsp","butter")]),("Tandoori",[ing(2,"tbsp","tandoori masala")]),("Mango Salsa",[ing(1,"","mango")])],
       steps=["Pat the fish dry and season well.","Rub with olive oil, garlic and the {vl}.","Heat a grill pan until very hot.","Grill the fish for 3 to 4 minutes on each side.","Squeeze lemon over and serve."]),
  dict(t="{v} Roast Chicken", cuisine="European", types=["main course","dinner"], mins=80, serv=4, pal=("#E9EDC9","#A3B18A"),
       base=[ing(1.5,"kg","whole chicken"),ing(2,"tbsp","olive oil"),ing(4,"","potatoes"),ing(1,"","lemon")],
       vars=[("Herb",[ing(1,"bunch","thyme"),ing(1,"bunch","rosemary")]),("Garlic Butter",[ing(4,"tbsp","butter"),ing(1,"head","garlic")]),("Peri Peri",[ing(3,"tbsp","peri peri sauce")]),("Honey Mustard",[ing(2,"tbsp","honey"),ing(2,"tbsp","mustard")]),("Lemon Pepper",[ing(1,"tbsp","cracked pepper")])],
       steps=["Heat the oven to 200 C.","Rub the chicken all over with olive oil and the {vl}.","Put the lemon inside and the potatoes around the chicken.","Roast for 70 minutes until the juices run clear.","Rest for 10 minutes before carving."]),
  dict(t="{v} Kebabs", cuisine="Middle Eastern", types=["main course","bbq"], mins=35, serv=4, pal=("#F8AD9D","#E07A5F"),
       base=[ing(1,"","red onion"),ing(1,"","bell pepper"),ing(2,"tbsp","olive oil"),ing(1,"tsp","cumin"),ing(8,"","skewers")],
       vars=[("Chicken Tikka",[ing(600,"g","chicken breast"),ing(150,"g","yogurt")]),("Seekh",[ing(600,"g","minced beef")]),("Lamb",[ing(600,"g","lamb")]),("Halloumi Veggie",[ing(250,"g","halloumi")]),("Shrimp",[ing(500,"g","shrimp")])],
       steps=["Cut the {vl} and vegetables into even pieces.","Mix with olive oil, cumin and salt and leave for 15 minutes.","Thread onto the skewers.","Grill over high heat, turning, for 10 to 12 minutes.","Serve with flatbread and yogurt sauce."]),
  dict(t="{v} Lentil Dal", cuisine="Indian", types=["main course","side dish"], mins=35, serv=4, pal=("#FFD6A5","#F3A712"),
       base=[ing(250,"g","red lentils"),ing(1,"","onion"),ing(1,"tsp","turmeric"),ing(1,"tsp","cumin seeds"),ing(2,"tbsp","ghee")],
       vars=[("Tadka",[ing(3,"","dried red chilies")]),("Spinach",[ing(200,"g","spinach")]),("Coconut",[ing(400,"ml","coconut milk")]),("Tomato",[ing(2,"","tomatoes")]),("Chana",[ing(200,"g","chana dal")])],
       steps=["Rinse the lentils and simmer with turmeric in water for 20 minutes.","Fry the onion in ghee until golden.","Add the cumin seeds and the {vl}.","Stir the mixture into the lentils.","Simmer for 5 minutes and serve with rice."]),
  dict(t="{v} Brownies", cuisine="American", types=["dessert","snack"], mins=40, serv=12, pal=("#B08968","#5E3023"),
       base=[ing(200,"g","dark chocolate"),ing(150,"g","butter"),ing(200,"g","sugar"),ing(3,"","eggs"),ing(100,"g","flour")],
       vars=[("Fudgy",[]),("Walnut",[ing(100,"g","walnuts")]),("Salted Caramel",[ing(100,"g","caramel sauce")]),("Peanut Butter",[ing(4,"tbsp","peanut butter")]),("Nutella",[ing(4,"tbsp","hazelnut spread")])],
       steps=["Heat the oven to 180 C and line a square tin.","Melt the chocolate and butter together.","Whisk in the sugar and eggs, then fold in the flour.","Stir through the {vl}.","Bake for 25 minutes and cool before slicing."]),
  dict(t="{v} Cake", cuisine="European", types=["dessert"], mins=60, serv=10, pal=("#FFC8DD","#FF8FAB"),
       base=[ing(250,"g","flour"),ing(200,"g","sugar"),ing(200,"g","butter"),ing(4,"","eggs"),ing(2,"tsp","baking powder")],
       vars=[("Classic Vanilla",[ing(2,"tsp","vanilla extract")]),("Chocolate",[ing(60,"g","cocoa powder")]),("Lemon Drizzle",[ing(2,"","lemons")]),("Carrot",[ing(3,"","carrots"),ing(1,"tsp","cinnamon")]),("Banana",[ing(3,"","ripe bananas")])],
       steps=["Heat the oven to 175 C and grease a cake tin.","Cream the butter and sugar until pale.","Beat in the eggs one at a time.","Fold in the flour, baking powder and the {vl}.","Bake for 40 minutes and cool before serving."]),
]

def lower_label(v):
    return v[0].lower() + v[1:] if v else v

recipes = []
rid = 1001
for b in BASES:
    for x in b["vars"]:
        v, extra = x[0], x[1]
        title = b["t"].format(v=v).replace("  "," ").strip()
        mins = max(10, b["mins"] + random.choice([-5,0,0,5,10]))
        ings = extra + b["base"]
        vl = x[2] if len(x) > 2 else (lower_label(v) if extra else "seasoning")
        steps = [{"number": i+1, "step": s.format(vl=vl)} for i, s in enumerate(b["steps"])]
        cuisine = b["cuisine"]
        dtype = b["types"][0]
        main_names = ", ".join(i["name"] for i in ings[:3])
        summary = (f"<b>{html.escape(title)}</b> is {'an' if cuisine[0] in 'AEIOU' else 'a'} {cuisine} {dtype} that takes about <b>{mins} minutes</b> "
                   f"and serves <b>{b['serv']}</b>. It is built around {main_names}, so it is easy to shop for. "
                   f"A good pick for {b['types'][1] if len(b['types'])>1 else dtype}, and simple enough for a weeknight.")
        recipes.append({
            "id": rid,
            "title": title,
            "image": f"/recipes/{rid}.svg",
            "imageType": "svg",
            "summary": summary,
            "readyInMinutes": mins,
            "servings": b["serv"],
            "cuisines": [cuisine],
            "dishTypes": b["types"],
            "extendedIngredients": ings,
            "analyzedInstructions": [{"steps": steps}],
        })
        # placeholder image
        c1, c2 = b["pal"]
        words = title.split()
        lines, cur = [], ""
        for w in words:
            if len(cur) + len(w) + 1 > 18 and cur:
                lines.append(cur); cur = w
            else:
                cur = (cur + " " + w).strip()
        lines.append(cur)
        y0 = 400 - (len(lines)-1)*36
        text = "".join(f'<text x="600" y="{y0 + i*72}" text-anchor="middle" font-family="Georgia, serif" font-size="60" font-weight="700" fill="#2C2B2B">{html.escape(l)}</text>' for i, l in enumerate(lines))
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>
<rect width="1200" height="800" fill="url(#g)"/>
<circle cx="600" cy="400" r="300" fill="#FFFFFF" fill-opacity="0.55"/>
<circle cx="600" cy="400" r="250" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-opacity="0.8"/>
<g fill="#FFFFFF" fill-opacity="0.85"><rect x="200" y="190" width="14" height="420" rx="7"/><rect x="986" y="190" width="14" height="420" rx="7"/></g>
{text}
<text x="600" y="720" text-anchor="middle" font-family="Arial, sans-serif" font-size="30" letter-spacing="4" fill="#2C2B2B" fill-opacity="0.7">{html.escape(cuisine.upper())} · {mins} MIN</text>
</svg>
'''
        os.makedirs(os.path.join(out_repo, "public/recipes"), exist_ok=True)
        with open(os.path.join(out_repo, f"public/recipes/{rid}.svg"), "w") as f:
            f.write(svg)
        rid += 1

os.makedirs(os.path.join(out_repo, "data"), exist_ok=True)
with open(os.path.join(out_repo, "data/recipes.json"), "w") as f:
    json.dump(recipes, f, indent=1, ensure_ascii=False)
print(len(recipes), "recipes")
