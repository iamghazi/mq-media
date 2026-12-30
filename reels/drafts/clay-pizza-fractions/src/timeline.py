# who: ollie (BMI detective, narrator), pip (makes the mistake), dee (cuts the slices)
SCENES = [
    [("ollie", "Your child added more pizza. And got less pizza. How?")],
    [("pip", "Easy! 1 plus 1 is 2. 2 plus 3 is 5. So it is 2 fifths!")],
    [("ollie", "Let's check with real pizza. Here is 1 half. Here is 1 third."), ("ollie", "And here is 2 fifths. It is smaller than the half!")],
    [("ollie", "This is a case for the BMI, the Bureau of Math Investigation. The mistake: adding the bottom numbers.")],
    [("dee", "Cut every pizza into 6 equal slices. 1 half is 3 sixths. 1 third is 2 sixths.")],
    [("ollie", "Now all the slices are the same size. 3 sixths plus 2 sixths is 5 sixths."), ("pip", "Oh! More pizza!")],
    [("ollie", "Your turn. What is 1 half plus 1 quarter? Write it in the comments. Follow for the next case.")],
]
VOICES = {"ollie": ("bm_george", 1.08), "pip": ("af_sky", 1.12), "dee": ("af_bella", 1.08)}
