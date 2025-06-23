print('3.Network Speed Tester – Check internet speed.')

import speedtest

def test_speed():
    print("=== Network Speed Tester ===")
    print("Testing download and upload speed. Please wait...\n")

    try:
        st = speedtest.Speedtest()
        st.get_best_server()

        download_speed = st.download()
        upload_speed = st.upload()

        print(f"Download Speed: {download_speed / 1_000_000:.2f} Mbps")
        print(f"Upload Speed: {upload_speed / 1_000_000:.2f} Mbps")
    except Exception as e:
        print(f"Error while testing speed: {e}")

if __name__ == "__main__":
    test_speed()


