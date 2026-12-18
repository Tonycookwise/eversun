"""Buyer-facing copy. Each guide points to real examples in products.csv."""
GUIDES = {
    'custom-tea-infuser-manufacturer': (
        'Custom Tea Infuser Manufacturer', 'Tea infusers',
        'Compare silicone characters, steel mesh filters and boxed pairs.',
        'EVERSUN makes character tea infusers for loose-leaf tea. Compare silicone designs with SUS304 mesh styles, then choose a stand, dish or gift presentation for your range.',
        'new-arrivals/ES036', 'Chick and rabbit tea infusers in a window box',
        ('ES001','ES013','ES036'), 'Tea Infusers', [
            ('Choose the filter', 'ES001 is a silicone rabbit with a separate stand. ES013 combines a panda figure with a stainless steel filter. For a longer handle and a resting dish, compare ES021.'),
            ('Check the shelf space', 'The ES001 box measures 5 × 4 × 11.5 cm. The ES036 two-piece window box measures 15 × 4.5 × 15 cm. Check the front and side measurements against your display plan.'),
            ('Request a sample', 'Send the item codes, preferred colors, quantity per design and destination country. For a new character, include a sketch and ask us to review the shape and packaging together.')
        ]),
    'private-label-kitchenware-manufacturer': (
        'Private Label Kitchenware Manufacturer', 'Private label',
        'Plan a coordinated range with your colors, logo and retail artwork.',
        'Start a private label range with an existing EVERSUN design. Choose the pieces you want to sell together and tell us which product and packaging details should carry your brand.',
        'collection-spatulas-display', 'Collection of coordinated spatula sets in a retail display',
        ('ES081','ES211','ES322'), 'Spatulas', [
            ('Define the assortment', 'A floral spatula set, a card of six bag clips and a utensil set with a stand have different shelf footprints. Specify the pieces per set and the number of designs for each store.'),
            ('Prepare the artwork', 'Share a vector logo, color references and placement preferences. Mark the areas that need a barcode, local-language text or retailer labels on the outer pack.'),
            ('Agree on the reference sample', 'Ask for confirmation of the materials, logo placement, packaging and applicable testing documents for each code. Review the sample and artwork before approving production.')
        ]),
    'custom-retail-packaging-for-kitchen-gadgets': (
        'Custom Retail Packaging for Kitchen Gadgets', 'Retail packaging',
        'Compare hanging cards, window boxes and counter displays.',
        'Match the pack to the place where customers will see it. Compare the footprint of a gift box with the space needed for a hanging card or a countertop display.',
        'collection-pizza-cutters-display', 'Pizza cutters presented for retail display',
        ('ES013','ES211','ES244'), 'Pizza Cutters', [
            ('For a hanging display', 'Compare the single dolphin pizza cutter on ES244 with the six clips on ES211. Send your maximum card width, hanging space and preferred position for the barcode.'),
            ('For a window box', 'ES013 shows the animal and steel filter through the window. ES036 shows two characters side by side. Tell us which faces and features should remain visible after packing.'),
            ('For a counter display', 'Send the available width, depth and height together with your preferred mix of designs. Ask for the proposed units per display, inner pack and shipping carton separately.')
        ]),
    'promotional-kitchen-gifts-supplier': (
        'Promotional Kitchen Gifts Supplier', 'Promotional gifts',
        'Choose a giveaway, a gift set or a themed campaign assortment.',
        'Compare compact kitchen gifts for a retail promotion, event or brand campaign. EVERSUN can review your selected product, logo and packaging as one project.',
        'collection-bag-clips-display', 'Decorative bag clips in a countertop display',
        ('ES016','ES211','ES244'), 'Bag Clips', [
            ('Choose the gift format', 'Consider a duck tea infuser for a tea promotion, a card of animal clips for a grocery campaign or a dolphin pizza cutter for a kitchen theme.'),
            ('Specify the branding', 'Tell us whether the logo belongs on the gift, the card or a separate insert. Include the number of artwork versions and any limits on the finished pack size.'),
            ('Plan the handover', 'Share the quantity per version, destination, distribution method and event date. Request separate estimates for sampling, production and delivery before scheduling the campaign.')
        ]),
    'seasonal-kitchenware-collections': (
        'Seasonal Kitchenware Collections', 'Seasonal ranges',
        'Build Easter, Halloween and Christmas assortments across categories.',
        'Plan seasonal kitchenware around a shared character or color palette. Compare single gifts, coordinated pairs and baking sets across the EVERSUN collection.',
        'collection-cookie-cutters-display', 'Seasonal cookie cutter sets in retail displays',
        ('ES146','ES041','ES100'), 'Cookie Cutters', [
            ('Easter', 'Pair the rabbit and chick tea infusers in ES036 with the Easter cutter set ES146. Check which items will hang and which will sit on the shelf before choosing pack widths.'),
            ('Halloween', 'Compare the mummy and Grim Reaper designs as singles or as the pair in ES039. ES041 has two packaging designs under one code. Select the version you want quoted.'),
            ('Christmas', 'Compare the snowman and elf gift set ES042 with ES100 for a baking and tea display. Share the planned in-store date and the quantities needed for each market.')
        ]),
    'oem-kitchen-utensils-manufacturer-in-china': (
        'OEM Kitchen Utensils Manufacturer in China', 'OEM kitchen utensils',
        'Prepare a product brief, sample checklist and packing requirements.',
        'EVERSUN develops kitchen utensils in Yangjiang, Guangdong, China. Start with a reference design or your own drawing and outline the changes you need for your market.',
        'new-arrivals/ES322', 'Gray kitchen utensil set with stand',
        ('ES322','ES333','ES081'), 'Kitchen Utensil Sets', [
            ('List the components', 'Use ES322 as a reference for a set with a stand or ES081 for a three-size spatula assortment. List the tools, dimensions and any storage accessories you need.'),
            ('Review the functional sample', 'Describe the intended use and specify material, handle finish, head shape and color requirements. Request the relevant food-contact documentation for the product and market.'),
            ('Confirm packing and inspection', 'Agree on the contents, labels and carton marks. Identify the dimensions, appearance and functions to check against the approved sample before shipment.')
        ])
}

# (guide key by topic, advice tailored to the range)
TEA, LABEL, PACK, GIFT, SEASON, OEM = GUIDES
RANGES = {
    'Tea Infusers': (TEA, 'Compare the infuser and stand separately. Each design has a specification page with material, weight, packing quantities and carton dimensions.'),
    'Spatulas': (LABEL, 'Compare individual printed spatulas with three-size sets. For a private label set, specify the head pattern, handle finish and sizes to include.'),
    'Baking Sets': (SEASON, 'Select a seasonal theme, then list the tools you want in each set. Send the pack size and space available for a printed gift message.'),
    'Cookie Cutters': (SEASON, 'Choose a group of shapes for each holiday. Ask for individual cutter dimensions and the number of sets per retail display.'),
    'Bag Clips': (GIFT, 'Compare single designs with cards of three or six clips. Specify how many motifs to mix on each card and where your logo should appear.'),
    'Kitchen Tongs': (OEM, 'Tell us whether the tongs are for ice, food preparation or serving. Include the preferred length, tip shape and hanging space.'),
    'Pizza Cutters': (PACK, 'Check the handle shape alongside the packaged view. Ask about blade dimensions, protection and the finished card width.'),
    'Drink Accessories': (GIFT, 'Select openers, stoppers or straws by motif. For a drinks promotion, include the intended bottle or cup dimensions in your brief.'),
    'Kitchen Utensil Sets': (OEM, 'Choose a handle style and list the tools for each set. If you need a stand, include the maximum assembled height and footprint.'),
    'Cutting Boards': (LABEL, 'Compare individual, nesting and stand-mounted boards. Specify the working area, thickness and available storage space.'),
    'Kitchen Scissors': (OEM, 'Tell us what the scissors will cut and which grip style you prefer. Ask for blade measurements and the protective packaging for the selected code.'),
    'Silicone Bento Boxes': (LABEL, 'Select a shape and ask about usable capacity, lid fit and care instructions. Include the shelf dimensions for your retail pack.'),
    'Silicone Cleaning Brushes': (PACK, 'Choose your fruit or character designs, then specify the intended cleaning surface. Ask for brush dimensions and the display footprint.')
}
