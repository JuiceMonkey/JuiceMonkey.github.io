"""Ingredient price list and matching rules for the Budget Meal Planner.

Each entry: id -> dict(
  name, size, unit ('g'|'ml'|'ea'|'clove'|'rib'|'slice'), price (No Frills, CAD), aisle, est (1 = estimated price),
  kw  = phrases that identify it in a recipe line (checked longest first across all items),
  cup = grams (g items) or ml (ml items) in one cup, for volume measures,
  each = grams/ml in one piece, when a recipe counts pieces of a g/ml item,
  pantry = 1 for cupboard basics (left off the list when "I already have basics" is ticked)).
The first 66 ids match the app's built-in list and prices.json; keep their name/size/unit unchanged.
"""

I = {}


def add(id, name, size, unit, price, aisle, kw, cup=None, each=None, est=0, pantry=0):
    I[id] = dict(name=name, size=size, unit=unit, price=price, aisle=aisle, kw=kw, cup=cup, each=each, est=est, pantry=pantry)


# ---- core (existing) ----
add('beef', 'Lean ground beef', 450, 'g', 9.00, 'Meat', ['ground beef', 'lean beef', 'hamburger meat', 'ground chuck', 'ground sirloin'], cup=225)
add('breast', 'Boneless chicken breasts', 841, 'g', 16.00, 'Meat', ['chicken breast', 'chicken breasts', 'cooked chicken', 'shredded chicken', 'chopped chicken', 'rotisserie chicken', 'chicken tenders', 'chicken cutlets', 'diced chicken', 'ground chicken', 'chicken meat', 'leftover turkey', 'chopped turkey', 'cooked turkey', 'shredded turkey'], cup=140, each=225)
add('thigh', 'Boneless chicken thighs', 696, 'g', 13.00, 'Meat', ['chicken thigh', 'chicken thighs', 'chicken drumsticks', 'chicken legs', 'bone-in chicken', 'whole chicken', 'chicken wings', 'chicken pieces'], each=150)
add('sausage', 'Italian sausage meat, 450 g', 450, 'g', 5.99, 'Meat', ['italian sausage', 'sausage', 'chorizo', 'kielbasa', 'bratwurst', 'breakfast sausage', 'smoked sausage', 'andouille'], each=100)
add('ham', 'Cooked ham, 600 g', 600, 'g', 10.00, 'Meat', ['ham', 'prosciutto', 'canadian bacon'], cup=140)
add('tuna', 'Light tuna in water, 170 g can', 170, 'g', 1.29, 'Pantry', ['tuna'], each=140)
add('eggs', 'Large eggs, dozen', 12, 'ea', 3.93, 'Dairy & eggs', ['egg', 'eggs', 'egg yolk', 'egg yolks', 'egg white', 'egg whites'])
add('milk', '2% milk', 4000, 'ml', 6.99, 'Dairy & eggs', ['milk', 'whole milk', 'skim milk', '2% milk', 'buttermilk', 'evaporated milk'], cup=240)
add('cheddar', 'Cheddar cheese, 400 g', 400, 'g', 5.99, 'Dairy & eggs', ['cheddar', 'cheese', 'monterey jack', 'pepper jack', 'colby', 'mexican cheese', 'shredded cheese', 'american cheese', 'swiss', 'gouda', 'provolone', 'havarti'], cup=113, each=28)
add('butter', 'Butter', 454, 'g', 6.00, 'Dairy & eggs', ['butter', 'unsalted butter', 'salted butter'], cup=227)
add('cream', 'Whipping cream 35%, 473 ml', 473, 'ml', 3.75, 'Dairy & eggs', ['heavy cream', 'whipping cream', 'heavy whipping cream', 'half and half', 'half-and-half', 'cream'], cup=240)
add('sour', 'Sour cream, 500 ml', 500, 'ml', 2.79, 'Dairy & eggs', ['sour cream'], cup=240)
add('ccheese', 'Cream cheese, 250 g', 250, 'g', 3.00, 'Dairy & eggs', ['cream cheese', 'neufchatel'], cup=230)
add('parm', 'Parmesan, 250 g', 250, 'g', 6.00, 'Dairy & eggs', ['parmesan', 'parmigiano', 'pecorino', 'romano', 'asiago', 'grana padano'], cup=100)
add('cottage', 'Cottage cheese, 500 g', 500, 'g', 4.49, 'Dairy & eggs', ['cottage cheese'], cup=225)
add('rice', 'Long grain white rice, 2 kg', 2000, 'g', 5.00, 'Pantry', ['rice', 'white rice', 'long grain rice', 'jasmine rice', 'basmati rice', 'cooked rice', 'instant rice'], cup=185)
add('pasta', 'Spaghetti, 900 g', 900, 'g', 2.00, 'Pantry', ['spaghetti', 'linguine', 'fettuccine', 'angel hair', 'noodles', 'lo mein', 'ramen', 'capellini', 'bucatini', 'udon', 'rice noodles', 'soba'], cup=100)
add('mac', 'Elbow macaroni or penne, 900 g', 900, 'g', 2.00, 'Pantry', ['macaroni', 'penne', 'pasta', 'rotini', 'ziti', 'shells', 'farfalle', 'bow tie', 'orzo', 'rigatoni', 'fusilli', 'gemelli', 'ditalini', 'cavatappi', 'orecchiette', 'tortellini', 'ravioli', 'lasagna noodles', 'gnocchi'], cup=100)
add('noodles', 'Egg noodles, 340 g', 340, 'g', 2.99, 'Pantry', ['egg noodles', 'wide egg noodles'], cup=60)
add('bread', 'Sliced bread (20 slices)', 20, 'slice', 2.48, 'Bakery', ['bread', 'sandwich bread', 'sourdough', 'toast', 'texas toast', 'whole wheat bread', 'french bread', 'baguette', 'ciabatta', 'bun', 'buns', 'hamburger buns', 'hot dog buns', 'rolls', 'slider buns', 'english muffin', 'english muffins', 'bagel', 'bagels', 'croissant', 'pita', 'naan', 'flatbread', 'french loaf'], cup=1.5)
add('tort', 'Large flour tortillas (10)', 10, 'ea', 3.75, 'Bakery', ['tortilla', 'tortillas', 'flour tortilla', 'flour tortillas', 'corn tortillas', 'corn tortilla', 'wraps', 'wrap'])
add('oats', 'Rolled oats, 1 kg', 1000, 'g', 3.00, 'Pantry', ['oats', 'rolled oats', 'old fashioned oats', 'quick oats', 'oatmeal', 'steel cut oats'], cup=90)
add('beans', 'Black beans, 540 ml can', 540, 'ml', 1.50, 'Pantry', ['black beans', 'beans', 'refried beans', 'navy beans', 'great northern beans', 'cannellini', 'white beans', 'butter beans', 'cannellini beans'], cup=240, each=540)
add('kidney', 'Kidney beans, 540 ml can', 540, 'ml', 1.50, 'Pantry', ['kidney beans', 'red kidney beans'], cup=240, each=540)
add('pinto', 'Pinto beans, 540 ml can', 540, 'ml', 1.50, 'Pantry', ['pinto beans'], cup=240, each=540, est=1)
add('tom', 'Diced tomatoes, 796 ml can', 796, 'ml', 1.69, 'Pantry', ['diced tomatoes', 'crushed tomatoes', 'whole tomatoes', 'canned tomatoes', 'petite diced tomatoes', 'stewed tomatoes', 'fire roasted tomatoes', 'tomatoes with green chiles', 'rotel', 'san marzano', 'whole peeled tomatoes'], cup=240, each=400)
add('paste', 'Tomato paste, 156 ml can', 156, 'ml', 1.00, 'Pantry', ['tomato paste'], cup=240, each=156)
add('tsauce', 'Tomato sauce, 680 ml can', 680, 'ml', 2.00, 'Pantry', ['tomato sauce', 'marinara', 'pasta sauce', 'spaghetti sauce', 'pizza sauce', 'passata', 'red sauce', 'enchilada sauce'], cup=240, each=400)
add('broth', 'Chicken broth, 900 ml', 900, 'ml', 1.79, 'Pantry', ['chicken broth', 'chicken stock', 'broth', 'stock', 'vegetable broth', 'vegetable stock', 'bouillon', 'better than bouillon', 'chicken bouillon'], cup=240)
add('bbroth', 'Beef broth, 900 ml', 900, 'ml', 1.79, 'Pantry', ['beef broth', 'beef stock', 'beef bouillon'], cup=240)
add('crumbs', 'Bread crumbs, 300 g', 300, 'g', 2.29, 'Pantry', ['breadcrumbs', 'bread crumbs', 'panko'], cup=110)
add('salsa', 'Salsa, 650 ml', 650, 'ml', 5.50, 'Pantry', ['salsa', 'salsa verde', 'pico de gallo'], cup=240)
add('mayo', 'Mayonnaise, 890 ml', 890, 'ml', 4.99, 'Pantry', ['mayonnaise', 'mayo', 'miracle whip'], cup=240)
add('ranch', 'Ranch dressing, 475 ml', 475, 'ml', 2.50, 'Pantry', ['ranch dressing', 'ranch', 'caesar dressing', 'italian dressing', 'salad dressing', 'vinaigrette', 'thousand island'], cup=240)
add('oyster', 'Oyster sauce, 510 ml', 510, 'ml', 4.29, 'Pantry', ['oyster sauce', 'hoisin', 'hoisin sauce', 'fish sauce', 'teriyaki sauce', 'stir fry sauce'], cup=240)
add('honey', 'Liquid honey, 500 g', 500, 'g', 7.00, 'Pantry', ['honey', 'maple syrup', 'agave', 'syrup', 'pancake syrup'], cup=340)
add('chips', 'Tortilla chips, 340 g', 340, 'g', 2.79, 'Pantry', ['tortilla chips', 'chips', 'nachos', 'crackers', 'saltines', 'croutons', 'pretzels'], cup=30)
add('tacoseas', 'Taco seasoning packet', 1, 'ea', 1.29, 'Pantry', ['taco seasoning', 'fajita seasoning', 'chili seasoning'], est=1)
add('ranchs', 'Ranch seasoning packet, 28 g', 1, 'ea', 1.50, 'Pantry', ['ranch seasoning', 'ranch mix', 'onion soup mix', 'italian dressing mix', 'gravy mix'])
add('applesauce', 'Unsweetened applesauce, 620 ml', 620, 'ml', 2.99, 'Pantry', ['applesauce', 'apple sauce'], cup=240, est=1)
add('raisins', 'Raisins, 375 g', 375, 'g', 3.49, 'Pantry', ['raisins', 'dried cranberries', 'craisins', 'dried fruit', 'chocolate chips', 'dates'], cup=150, est=1)
add('potato', 'Potatoes, 5 lb bag', 2270, 'g', 2.50, 'Produce', ['potato', 'potatoes', 'russet', 'russet potatoes', 'yukon gold', 'yukon gold potatoes', 'baby potatoes', 'red potatoes', 'hash browns', 'gold potatoes'], cup=150, each=225)
add('onion', 'Yellow onions, 3 lb bag', 1360, 'g', 3.49, 'Produce', ['onion', 'onions', 'yellow onion', 'red onion', 'white onion', 'sweet onion', 'shallot', 'shallots', 'pearl onions'], cup=160, each=200)
add('carrot', 'Carrots, 3 lb bag', 1360, 'g', 3.49, 'Produce', ['carrot', 'carrots', 'baby carrots', 'shredded carrots', 'matchstick carrots'], cup=130, each=70)
add('garlic', 'Garlic, 3 bulbs (~30 cloves)', 30, 'clove', 0.99, 'Produce', ['garlic', 'garlic clove', 'garlic cloves', 'minced garlic'], cup=48)
add('celery', 'Celery stalks (~10 ribs)', 10, 'rib', 2.99, 'Produce', ['celery', 'celery rib', 'celery ribs', 'celery stalk', 'celery stalks'], cup=2)
add('gonion', 'Green onions, bunch of ~6', 6, 'ea', 1.99, 'Produce', ['green onion', 'green onions', 'scallion', 'scallions', 'chives', 'spring onion', 'spring onions'], cup=10)
add('cabbage', 'Green cabbage, 1 head', 1, 'ea', 3.49, 'Produce', ['cabbage', 'green cabbage', 'red cabbage', 'purple cabbage', 'coleslaw mix', 'napa cabbage', 'bok choy', 'coleslaw'], cup=0.1, est=1)
add('gtom', 'Grape tomatoes, 1 pint', 1, 'ea', 3.99, 'Produce', ['grape tomatoes', 'cherry tomatoes'], cup=0.5, est=1)
add('lime', 'Lime', 1, 'ea', 0.50, 'Produce', ['lime', 'limes', 'lime juice'], cup=8, est=1)
add('mush', 'White mushrooms, 227 g', 227, 'g', 3.29, 'Produce', ['mushroom', 'mushrooms', 'cremini', 'baby bella', 'portobello', 'button mushrooms', 'shiitake'], cup=70, each=20)
add('spinach', 'Baby spinach, 142 g', 142, 'g', 4.00, 'Produce', ['spinach', 'baby spinach', 'frozen spinach', 'arugula', 'spring mix', 'mixed greens', 'salad greens'], cup=30)
add('banana', 'Bananas (bunch of ~7)', 7, 'ea', 1.75, 'Produce', ['banana', 'bananas'], cup=1.5)
add('broc', 'Broccoli crown', 1, 'ea', 2.49, 'Produce', ['broccoli', 'broccoli florets', 'frozen broccoli', 'broccolini'], cup=0.25)
add('pepper', 'Bell peppers, 4-pack', 4, 'ea', 4.47, 'Produce', ['bell pepper', 'bell peppers', 'red bell pepper', 'green bell pepper', 'yellow bell pepper', 'orange bell pepper', 'poblano', 'poblano pepper', 'red pepper', 'green pepper'], cup=0.7)
add('fveg', 'Frozen peas & carrots / mixed veg, 750 g', 750, 'g', 3.00, 'Frozen', ['frozen mixed vegetables', 'mixed vegetables', 'frozen vegetables', 'peas and carrots', 'stir fry vegetables', 'frozen veggies', 'mixed veggies', 'vegetable medley'], cup=135)
add('corn', 'Frozen corn, 750 g', 750, 'g', 3.00, 'Frozen', ['corn', 'frozen corn', 'corn kernels', 'canned corn', 'sweet corn'], cup=150)
add('peas', 'Frozen peas, 750 g', 750, 'g', 3.00, 'Frozen', ['peas', 'frozen peas', 'green peas', 'snow peas', 'snap peas', 'edamame'], cup=145)
add('blue', 'Frozen blueberries, 600 g', 600, 'g', 5.99, 'Frozen', ['blueberries', 'berries', 'frozen berries', 'strawberries', 'raspberries', 'mixed berries', 'cherries', 'frozen fruit'], cup=150, est=1)
add('oil', 'Cooking oil, 946 ml', 946, 'ml', 5.49, 'Pantry', ['oil', 'olive oil', 'cooking oil', 'vegetable oil', 'canola oil', 'neutral oil', 'avocado oil', 'extra virgin olive oil', 'cooking spray', 'non-stick spray'], cup=240, est=1, pantry=1)
add('soy', 'Soy sauce, 410 ml', 410, 'ml', 2.99, 'Pantry', ['soy sauce', 'tamari', 'low sodium soy sauce', 'coconut aminos'], cup=240, est=1, pantry=1)
add('spice', 'Spices & dried herbs (chili powder, cumin, paprika, oregano, curry, ginger…)', 1, 'ea', 8.00, 'Pantry', [], est=1, pantry=1)
add('flour', 'All-purpose flour, 2.5 kg', 2500, 'g', 5.49, 'Pantry', ['flour', 'all-purpose flour', 'all purpose flour', 'whole wheat flour', 'self-rising flour', 'bread flour', 'cornmeal', 'cornstarch', 'corn starch', 'masa'], cup=125, est=1, pantry=1)
add('sugar', 'Sugar, white & brown', 2000, 'g', 4.49, 'Pantry', ['sugar', 'brown sugar', 'white sugar', 'granulated sugar', 'powdered sugar', 'light brown sugar', 'dark brown sugar'], cup=200, est=1, pantry=1)
add('cond', 'Condiments (Worcestershire, mustard, relish, ketchup, sriracha, sesame oil, vinegar, lemon juice)', 1, 'ea', 12.00, 'Pantry', [], est=1, pantry=1)
add('bake', 'Baking basics (vanilla, baking powder, cornstarch)', 1, 'ea', 8.00, 'Pantry', [], est=1, pantry=1)

# ---- new items (prices estimated from typical No Frills Kelowna prices; the weekly update replaces them) ----
E = 1
add('pork', 'Boneless pork loin chops, ~900 g', 900, 'g', 11.70, 'Meat', ['pork chop', 'pork chops', 'pork loin', 'pork tenderloin', 'pork shoulder', 'pork butt', 'pork roast', 'pulled pork', 'pork'], cup=140, each=180, est=E)
add('gpork', 'Ground pork, 450 g', 450, 'g', 5.50, 'Meat', ['ground pork'], cup=225, est=E)
add('gturkey', 'Ground turkey, 450 g', 450, 'g', 7.50, 'Meat', ['ground turkey'], cup=225, est=E)
add('bacon', 'Bacon, 375 g', 375, 'g', 6.49, 'Meat', ['bacon', 'pancetta', 'turkey bacon'], each=20, est=E)
add('steak', 'Stewing beef / steak, ~700 g', 700, 'g', 15.00, 'Meat', ['steak', 'flank steak', 'sirloin', 'beef chuck', 'chuck roast', 'stew meat', 'stewing beef', 'beef stew meat', 'skirt steak', 'roast beef', 'beef roast', 'brisket', 'short ribs', 'rump roast', 'corned beef'], each=225, est=E)
add('shrimp', 'Frozen raw shrimp, 340 g', 340, 'g', 9.99, 'Frozen', ['shrimp', 'prawns'], cup=150, est=E)
add('fish', 'Frozen white fish fillets, 680 g', 680, 'g', 11.99, 'Frozen', ['salmon', 'cod', 'tilapia', 'white fish', 'fish fillets', 'haddock', 'pollock', 'halibut', 'trout', 'fish'], each=150, est=E)
add('hotdog', 'Hot dogs / smoked sausages, 450 g', 450, 'g', 4.49, 'Meat', ['hot dog', 'hot dogs', 'frankfurters', 'pepperoni', 'salami', 'deli meat', 'deli turkey', 'turkey breast', 'sliced turkey'], each=50, est=E)
add('tofu', 'Firm tofu, 454 g', 454, 'g', 3.29, 'Produce', ['tofu', 'extra firm tofu', 'firm tofu', 'tempeh'], cup=250, est=E)
add('mozz', 'Mozzarella, shredded, 320 g', 320, 'g', 6.49, 'Dairy & eggs', ['mozzarella', 'fresh mozzarella', 'italian cheese blend', 'pizza cheese', 'string cheese'], cup=113, each=28, est=E)
add('feta', 'Feta cheese, 200 g', 200, 'g', 4.99, 'Dairy & eggs', ['feta', 'goat cheese', 'cotija', 'queso fresco', 'blue cheese', 'gorgonzola'], cup=150, est=E)
add('ricotta', 'Ricotta, 475 g', 475, 'g', 4.99, 'Dairy & eggs', ['ricotta'], cup=245, est=E)
add('yogurt', 'Plain yogurt, 750 g', 750, 'g', 3.49, 'Dairy & eggs', ['yogurt', 'greek yogurt', 'plain yogurt', 'vanilla yogurt'], cup=245)
add('coconut', 'Coconut milk, 400 ml can', 400, 'ml', 1.99, 'Pantry', ['coconut milk', 'coconut cream', 'lite coconut milk'], cup=240, each=400, est=E)
add('chickpea', 'Chickpeas, 540 ml can', 540, 'ml', 1.50, 'Pantry', ['chickpeas', 'garbanzo beans', 'garbanzo'], cup=240, each=540, est=E)
add('lentil', 'Dry lentils, 900 g', 900, 'g', 3.99, 'Pantry', ['lentils', 'red lentils', 'brown lentils', 'green lentils', 'split peas'], cup=190, est=E)
add('quinoa', 'Quinoa, 900 g', 900, 'g', 7.99, 'Pantry', ['quinoa', 'couscous', 'bulgur', 'farro', 'barley'], cup=170, est=E)
add('pb', 'Peanut butter, 1 kg', 1000, 'g', 4.50, 'Pantry', ['peanut butter', 'almond butter', 'sunflower butter', 'tahini'], cup=256)
add('nuts', 'Nuts, 400 g', 400, 'g', 7.99, 'Pantry', ['peanuts', 'walnuts', 'almonds', 'pecans', 'cashews', 'nuts', 'sunflower seeds', 'pumpkin seeds', 'pepitas', 'sesame seeds', 'chia seeds', 'flax', 'flaxseed', 'hemp seeds', 'coconut flakes', 'shredded coconut'], cup=140, est=E)
add('olives', 'Olives / pickled vegetables, 375 ml', 375, 'ml', 3.99, 'Pantry', ['olives', 'kalamata', 'capers', 'artichoke', 'artichoke hearts', 'roasted red peppers', 'sun-dried tomatoes', 'pickles', 'pickled jalapeños', 'banana peppers', 'pepperoncini', 'sauerkraut'], cup=240, est=E)
add('chilis', 'Canned green chilies / chipotles, 127 ml', 127, 'ml', 2.29, 'Pantry', ['green chiles', 'green chilies', 'diced green chiles', 'chipotle', 'chipotles in adobo', 'chipotle peppers', 'adobo'], cup=240, each=60, est=E)
add('pesto', 'Pesto, 190 ml', 190, 'ml', 4.49, 'Pantry', ['pesto'], cup=240, est=E)
add('bbq', 'BBQ sauce, 455 ml', 455, 'ml', 2.99, 'Pantry', ['bbq sauce', 'barbecue sauce', 'buffalo sauce', 'hot sauce', 'sweet chili sauce', 'gochujang', 'sriracha mayo', 'chili garlic sauce', 'sambal'], cup=240, est=E)
add('hummus', 'Hummus, 283 g', 283, 'g', 3.99, 'Dairy & eggs', ['hummus'], cup=245, est=E)
add('curry', 'Curry paste, 114 ml', 114, 'ml', 3.99, 'Pantry', ['curry paste', 'red curry paste', 'green curry paste', 'thai curry paste', 'yellow curry paste'], cup=240, est=E)
add('jam', 'Jam, 500 ml', 500, 'ml', 3.99, 'Pantry', ['jam', 'jelly', 'preserves', 'marmalade'], cup=240, est=E)
add('cocoa', 'Cocoa powder, 225 g', 225, 'g', 4.49, 'Pantry', ['cocoa', 'cocoa powder', 'unsweetened cocoa'], cup=85, est=E, pantry=1)
add('pumpkin', 'Pumpkin purée, 796 ml can', 796, 'ml', 3.49, 'Pantry', ['pumpkin puree', 'pumpkin purée', 'canned pumpkin', 'pumpkin'], cup=240, est=E)
add('biscuit', 'Refrigerated biscuit / pizza dough, ~400 g', 400, 'g', 4.49, 'Bakery', ['biscuits', 'biscuit dough', 'pizza dough', 'crescent rolls', 'puff pastry', 'pie crust', 'refrigerated biscuits'], each=50, est=E)
add('sweetpot', 'Sweet potatoes, 3 lb', 1360, 'g', 4.99, 'Produce', ['sweet potato', 'sweet potatoes', 'yam', 'yams', 'butternut squash', 'squash', 'acorn squash', 'spaghetti squash'], cup=135, each=250, est=E)
add('zucchini', 'Zucchini, 2', 400, 'g', 2.99, 'Produce', ['zucchini', 'yellow squash', 'summer squash', 'eggplant', 'cucumber', 'cucumbers', 'english cucumber'], cup=125, each=200, est=E)
add('tomato', 'Tomatoes, on the vine, ~600 g', 600, 'g', 3.99, 'Produce', ['tomato', 'tomatoes', 'roma tomatoes', 'roma tomato', 'plum tomatoes', 'beefsteak tomato'], cup=180, each=120, est=E)
add('lettuce', 'Romaine lettuce', 1, 'ea', 2.49, 'Produce', ['lettuce', 'romaine', 'iceberg', 'butter lettuce', 'kale', 'swiss chard', 'collard greens', 'greens'], cup=0.15, est=E)
add('avocado', 'Avocados, 4-pack', 4, 'ea', 4.99, 'Produce', ['avocado', 'avocados', 'guacamole'], cup=1.5, est=E)
add('lemon', 'Lemons, 3', 3, 'ea', 2.49, 'Produce', ['lemon', 'lemons', 'lemon zest', 'fresh lemon'], cup=5, est=E)
add('herbs', 'Fresh herbs (cilantro, parsley or basil), bunch', 1, 'ea', 1.49, 'Produce', ['cilantro', 'parsley', 'fresh parsley', 'basil', 'fresh basil', 'dill', 'fresh dill', 'mint', 'fresh mint', 'fresh herbs', 'thyme sprigs', 'rosemary sprigs', 'fresh cilantro'], cup=1, est=E)
add('ginger', 'Fresh ginger, ~100 g', 100, 'g', 1.00, 'Produce', ['fresh ginger', 'ginger root', 'grated ginger', 'ginger paste'], cup=96, each=30, est=E)
add('jalap', 'Jalapeños, ~4', 4, 'ea', 1.00, 'Produce', ['jalapeño', 'jalapeno', 'jalapeños', 'jalapenos', 'serrano', 'serrano pepper', 'chili pepper', 'thai chili', 'fresno'], cup=1, est=E)
add('apple', 'Apples, 6 lb bag (~16)', 16, 'ea', 7.00, 'Produce', ['apple', 'apples', 'pear', 'pears', 'granny smith', 'honeycrisp'], cup=1.25)
add('fruit', 'Fresh fruit (oranges, mango or pineapple)', 1, 'ea', 2.99, 'Produce', ['orange', 'oranges', 'mango', 'mangoes', 'pineapple', 'peach', 'peaches', 'grapes', 'kiwi', 'orange juice', 'clementines'], cup=1, est=E)
add('cauli', 'Cauliflower, 1 head', 1, 'ea', 3.99, 'Produce', ['cauliflower', 'riced cauliflower', 'cauliflower rice', 'brussels sprouts', 'asparagus', 'green beans', 'frozen green beans'], cup=0.2, est=E)
add('hashb', 'Frozen hash browns / fries, 1 kg', 1000, 'g', 3.99, 'Frozen', ['frozen hash browns', 'tater tots', 'french fries', 'frozen fries', 'shredded hash browns'], cup=150, est=E)
add('stuffing', 'Stuffing mix, 170 g box', 170, 'g', 2.49, 'Pantry', ['stuffing', 'leftover stuffing', 'stuffing mix'], cup=60, est=E)
add('cransauce', 'Cranberry sauce, 348 ml can', 348, 'ml', 2.79, 'Pantry', ['cranberry sauce', 'leftover cranberry sauce'], cup=240, est=E)

# words that mean a cupboard spice or condiment: matched after everything else
SPICE_WORDS = ['salt', 'pepper flakes', 'black pepper', 'pepper', 'chili powder', 'cumin', 'paprika', 'smoked paprika', 'oregano', 'basil leaves', 'dried basil', 'thyme', 'rosemary', 'sage', 'italian seasoning',
               'garlic powder', 'onion powder', 'cayenne', 'red pepper flakes', 'crushed red pepper', 'cinnamon', 'nutmeg', 'ginger', 'ground ginger', 'turmeric', 'curry powder', 'garam masala', 'coriander',
               'bay leaf', 'bay leaves', 'allspice', 'cloves', 'cardamom', 'seasoning', 'seasoning salt', 'creole seasoning', 'cajun seasoning', 'old bay', 'five spice', 'herbs de provence', 'marjoram', 'dill weed',
               'mustard powder', 'dry mustard', 'celery seed', 'fennel seed', 'everything bagel seasoning', 'lemon pepper', 'adobo seasoning', 'chili flakes', 'parsley flakes', 'dried parsley', 'dried oregano', 'dried thyme', 'msg', 'sazon']
COND_WORDS = ['worcestershire', 'mustard', 'dijon', 'ketchup', 'relish', 'sriracha', 'sesame oil', 'vinegar', 'rice vinegar', 'apple cider vinegar', 'balsamic', 'red wine vinegar', 'lemon juice', 'liquid smoke', 'hot sauce', 'wine', 'red wine', 'white wine', 'beer', 'mirin', 'water', 'ice', 'coffee', 'brewed coffee']
BAKE_WORDS = ['baking powder', 'baking soda', 'vanilla', 'vanilla extract', 'yeast', 'instant yeast', 'cornstarch', 'corn starch', 'gelatin', 'food coloring', 'almond extract']
