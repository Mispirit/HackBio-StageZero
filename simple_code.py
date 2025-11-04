team = [
    {
        "Name": "Aworetan Olamide",
        "Slack Username": "Olamide_etan",
        "Country": "Nigeria",
        "Hobby": "Swimming",
        "Affiliation": "Kazlat Public Analyst Laboratory",
        "DNA Sequence": "ATGGAGGAGCCGCAGTCAGATCCTAGCGTCGAGCCCCCTCTGAGTCAGGAAACATTTTCAGACCTAT",
    },
    {
        "Name": "Faith Omondi",
        "Slack Username": "Faith",
        "Country": "Kenya",
        "Hobby": "Drawing",
        "Affiliation": "University of Nairobi",
        "DNA Sequence": "ATGGCCCTGTGGATGCGCCTCCTGCCCCTGCTGGCGCTGCTGGCCCTCTGGGGACCTGACCCAG",
    },
    {
        "Name": "Shreya Venugopalan Omesh Chendilkumar",
        "Slack Username": "Shreya",
        "Country": "India",
        "Hobby": "Listening to music",
        "Affiliation": "Anna University",
        "DNA Sequence": "AGTGCAGACGCGGCTCCTAGCGGATGGGTGCTATTGTGAGGCGGTTGTAGAAGGTATGAGGAGGCTGT",
    },
    {
        "Name": "Taiwo Bankole",
        "Slack Username": "Taiwo Bankole",
        "Country": "Nigeria",
        "Hobby": "Reading",
        "Affiliation": "University of Maryland",
        "DNA Sequence": "ACAGCCCACAAAATTCCACCTGCTCACAGGTTGGCTGGCTCGACCCAGGTGGTGTCCCCTGCTCTGAGCC",
    },
    {
        "Name": "Adeyeye Daniel",
        "Slack Username": "Adeyeye Daniel",
        "Country": "Nigeria",
        "Hobby": "Writing",
        "Affiliation": "Mohammed VI Polytechnic University",
        "DNA Sequence": "ATGCGTACGTTAGCCTGACCGGATCGTTAAGGCTGATCGGCAATGCCGTTGATCCTGAGCTTGGACGATGCT",
    },
    {
        "Name": "Ofosaren Favour Oghenevwerhie",
        "Slack Username": "Ofosaren Favour",
        "Country": "Nigeria",
        "Hobby": "Dancing",
        "Affiliation": "Delta State University",
        "DNA Sequence": "ATGCGTACCTGAACTGCTTAGGCTTACGGAATCGTAA",
    },
    {
        "Name": "Oyiyechukwu Elizabeth Chikelu",
        "Slack Username": "Elizabeth Chikelu",
        "Country": "Nigeria",
        "Hobby": "Writing",
        "Affiliation": "Enugu State University of Science and Technology, Nigeria",
        "DNA Sequence": "AGCTCCCGGCCAAGCCAGCACCATGGCCAGATACCGATGCTGCCGCAGCAAAAGCAGGAGCAGATGCCGC",
    },
    {
        "Name": "Jana Zaki",
        "Slack Username": "Jana Zaki",
        "Country": "UK",
        "Hobby": "Drawing",
        "Affiliation": "UCL",
        "DNA Sequence": "ATGCGTACCTGAACTGCTTAGGCTTACGGAATCGTAA",
    },
    {
        "Name": "Ayooluwa Daniel Onajoko",
        "Slack Username": "Ayooluwa Daniel",
        "Country": "Nigeria",
        "Hobby": "Playing Chess",
        "Affiliation": "Nigerian Institute of Medical Research (NIMR)",
        "DNA Sequence": "ATGGGTCACAGCGGCAGATAAAAGCAGGTGCGTCCTTGTTCGAGAGTCTGCGTCCTC",
    }
]

# Print each member's details
for member in team:
    print(f"Name: {member['Name']}")
    print(f"Slack Username: {member['Slack Username']}")
    print(f"Country: {member['Country']}")
    print(f"Hobby: {member['Hobby']}")
    print(f"Affiliation: {member['Affiliation']}")
    print(f"DNA Sequence: {member['DNA Sequence']}")
    print("-" * 60)
