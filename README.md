# WIP, NOTHING IS IMPLEMETED YET

# ListenBrainz Recap
ListenBrainz Recap is a small program to download ListenBrainz statistics and work with them locally to generate recaps either as simple text to view for yourself or images to share

# How to use 
1. ListenBrainz requires authentication. You should create an account and connect it to the program using
```lb-recap auth <username> <token>```

2. If you are using the program for the first time, you may want to download your full listen history. You can do it using
```lb-recap load```

3. After having your history downloaded, do not download it again every time to update it, but update it using
```lb-recap update```

4. You can see a formatted recap in the terminal using
```lb-recap peek <time> //<time> being 1d, 1w, 1m, etc.```

5. You can generate an image using
```lb-recap gen <time> //<time> being 1d, 1w, 1m, etc.```
