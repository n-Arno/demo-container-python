import logging, signal, sys
from time import sleep


class Job:
    def __init__(self):
        signal.signal(signal.SIGINT, self.handler_sigint)
        signal.signal(signal.SIGTERM, self.handler_sigterm)
        self.config_logger()

    def config_logger(self):
        self.logger = logging.getLogger()
        self.logger.setLevel(logging.INFO)
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def handler_sigint(self, signum, frame):
        self.logger.warning("'Fake Job' interrupted")
        sys.exit(0)

    def handler_sigterm(self, signum, frame):
        self.logger.error("'Fake Job' terminated")
        sys.exit(0)

    def run(self):
        self.logger.info("Starting 'Fake Job', logs are printed every 30s for one hour")
        for i in range(120):
            sleep(30)
            self.logger.info(f"{(i+1)/1.2:.2f} %")
        self.logger.info("'Fake Job' ended")
        sys.exit(0)


def main():
    job = Job()
    job.run()


if __name__ == "__main__":
    main()
