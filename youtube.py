from pytubefix import YouTube
from pathlib import Path


def clear_screen() -> None:
    print("\033[H\033[J", end="") 
        
        
def pause() -> None:
    input("Press Enter to continue")


class YouTubeDownloader:
    def __init__(self, link: str):
        self.yt = YouTube(link)
        
        
    def get_title(self) -> str:
        return self.yt.title  
    
    
    def download_video(self) -> str | None :
        """Downloads highest quality MP4 video"""
        stream = (
            self.yt.streams
            .filter(progressive=True, file_extension="mp4")
            .order_by("resolution")
            .desc()
            .first()
        )
        if stream:
            return stream.download()
           
            
    def download_audio(self) -> str | None:
        """Downloads video audio"""
        stream = (
            self.yt.streams
            .filter(only_audio=True)
            .first()
        )
        if stream:
            return stream.download()
            
            
    def video_info(self) -> dict[str, str]:
        """Returns video title, author, and duration"""
        duration_in_seconds = self.yt.length
        
        hours, remainder = divmod(duration_in_seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        duration_polished = f"{hours:02}:{minutes:02}:{seconds:02}"
        
        return {
            "title": self.yt.title,
            "author": self.yt.author, 
            "duration": duration_polished, 
        }
        
        
    def available_resolutions(self) -> list[str]:
        """Returns available MP4 resolutions"""
        resolutions = set()
        
        for stream in self.yt.streams.filter(file_extension="mp4"):
            if stream.resolution:
                resolutions.add(stream.resolution)
        
        return sorted(resolutions)
           
            
def main() -> None:
    link = input("Enter Link: ")
        
    try:
        video = YouTubeDownloader(link)
    except Exception as e:
        print(f"⚠ Error loading video: {e}")
        return
    
    while True:
        clear_screen()
        
        title = "🎥 Katherine's YouTube Downloader"
    
        print("=" * 34)
        print(title)
        print("=" * 34)
        
        print(f"\nLoaded: {video.get_title()}\n")
        
        menu = input(
            "Choose an option\n"
            "1. Download Video\n"
            "2. Download Audio Only\n"
            "3. Show Video Information\n"
            "4. Show Available Resolutions\n"
            "5. Exit\n"
            "\n>>> "
            )
        
        match menu:
            case "1":
                
                path = video.download_video()
                if path:
                    print(f"\n✓ Saved to: {Path(path).parent}")
                else:
                    print("✗ Download Unsuccessful")
                print("  ")
                pause()
                
            case "2":
                path = video.download_audio()
                
                if path:
                    print(f"\n✓ Saved to: {Path(path).parent}")
                else:
                    print("✗ Download Unsuccessful")
                print("  ")
                pause()
                
            case "3":
                info = video.video_info()
                print("\n")
                for key, value in info.items():
                    print(f"{key.capitalize()}: {value}")
                print()
                pause()
                
            case "4":
                print()
                for resolution in video.available_resolutions():
                    print(resolution)
                print()
                pause()
                
            case "5":
                break
            
            case _:
                print("⚠ Unknown Option. Please retry using options 1-5.")
                pause()
                
                
if __name__ == "__main__":
    main()
    