import kagglehub

# downloading and getting games dataset 
path = kagglehub.dataset_download(
    "mohamedhanyyy/video-games",
    path="Games.csv",
    output_dir="."
)
