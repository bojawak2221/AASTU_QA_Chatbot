<<<<<<< HEAD

import pandas as pd

df = pd.read_csv("faq_dataset.csv")

improvements = {
    17: (
        "How can I borrow a library book? | "
        "What is the process for checking out a book? | "
        "How do I take a book from the library? | "
        "How can I check out a library book?"
    ),

    18: (
        "Can I renew a borrowed book? | "
        "Can I extend the time for keeping a book? | "
        "How do I extend my library book loan? | "
        "Can I keep a borrowed book for longer?"
    ),

    19: (
        "What should I do if I lose a library book? | "
        "What happens if a library book is missing? | "
        "What should I do if I cannot find a borrowed book?"
    ),

    20: (
        "Does the library provide digital resources? | "
        "Are online books and journals available? | "
        "Can I access electronic books in the library? | "
        "Does the library have e-books?"
    ),

    23: (
        "Can I replace a damaged student ID? | "
        "How can I replace my broken ID card? | "
        "What should I do if my student ID is damaged?"
    ),

    24: (
        "Why is my student ID important? | "
        "What is the purpose of having a student ID? | "
        "Why do students need an identification card?"
    ),

    32: (
        "Galmee irratti sanadoonni maal barbaachisu? | "
        "Galmaa'uuf waraqaan ragaa kamtu na barbaachisa? | "
        "Galmee semesterii keessatti sanadoota akkamii dhiyeessuu qaba?"
    ),

    33: (
        "Galmeen semesterii yoom jalqaba? | "
        "Barattoonni yeroo kamitti galmaa'uu jalqabu? | "
        "Guyyaan galmee semesterii yoom ta'a?"
    ),

    36: (
        "Sagantaa qormaataa eessaa argadha? | "
        "Beellama qormaataa koo akkamittan beeka? | "
        "Yeroo qormaata koo akkamittan ilaala?"
    ),

    40: (
        "Rakkoo sagantaa qormaataa akkamittan gabaasa? | "
        "Dogoggora sagantaa qormaataa eenyutti hima? | "
        "Yoo sagantaa qormaataa koo irratti rakkoon jiraate maal godha?"
    )
}

for faq_id, new_question in improvements.items():
    df.loc[df["id"] == faq_id, "question"] = new_question

df.to_csv("faq_dataset.csv", index=False, encoding="utf-8")

print("Dataset improved successfully!")
print("Total FAQ records:", len(df))
print("Updated FAQ records:", len(improvements))
=======

import pandas as pd

df = pd.read_csv("faq_dataset.csv")

improvements = {
    17: (
        "How can I borrow a library book? | "
        "What is the process for checking out a book? | "
        "How do I take a book from the library? | "
        "How can I check out a library book?"
    ),

    18: (
        "Can I renew a borrowed book? | "
        "Can I extend the time for keeping a book? | "
        "How do I extend my library book loan? | "
        "Can I keep a borrowed book for longer?"
    ),

    19: (
        "What should I do if I lose a library book? | "
        "What happens if a library book is missing? | "
        "What should I do if I cannot find a borrowed book?"
    ),

    20: (
        "Does the library provide digital resources? | "
        "Are online books and journals available? | "
        "Can I access electronic books in the library? | "
        "Does the library have e-books?"
    ),

    23: (
        "Can I replace a damaged student ID? | "
        "How can I replace my broken ID card? | "
        "What should I do if my student ID is damaged?"
    ),

    24: (
        "Why is my student ID important? | "
        "What is the purpose of having a student ID? | "
        "Why do students need an identification card?"
    ),

    32: (
        "Galmee irratti sanadoonni maal barbaachisu? | "
        "Galmaa'uuf waraqaan ragaa kamtu na barbaachisa? | "
        "Galmee semesterii keessatti sanadoota akkamii dhiyeessuu qaba?"
    ),

    33: (
        "Galmeen semesterii yoom jalqaba? | "
        "Barattoonni yeroo kamitti galmaa'uu jalqabu? | "
        "Guyyaan galmee semesterii yoom ta'a?"
    ),

    36: (
        "Sagantaa qormaataa eessaa argadha? | "
        "Beellama qormaataa koo akkamittan beeka? | "
        "Yeroo qormaata koo akkamittan ilaala?"
    ),

    40: (
        "Rakkoo sagantaa qormaataa akkamittan gabaasa? | "
        "Dogoggora sagantaa qormaataa eenyutti hima? | "
        "Yoo sagantaa qormaataa koo irratti rakkoon jiraate maal godha?"
    )
}

for faq_id, new_question in improvements.items():
    df.loc[df["id"] == faq_id, "question"] = new_question

df.to_csv("faq_dataset.csv", index=False, encoding="utf-8")

print("Dataset improved successfully!")
print("Total FAQ records:", len(df))
print("Updated FAQ records:", len(improvements))
>>>>>>> 3b09ed5d16ddb7fa368e9954367556d94a12ee03
