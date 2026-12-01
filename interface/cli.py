"""
MemoryBox - Command Line Interface
"""


from interface.display import banner


class CLI:


    def __init__(self, processor):

        self.processor = processor


    def run(self):

        print(banner())


        print(
            "Welcome to MemoryBox!"
        )


        print(
            "Type HELP to see available commands."
        )


        while True:

            try:

                source = input(
                    "\nMemoryBox> "
                ).strip()


            except (EOFError, KeyboardInterrupt):

                print(
                    "\nGoodbye. Your memories are safe."
                )

                break


            if not source:

                continue


            result = self.processor.execute(source)


            if result == "__QUIT__":

                print(
                    "Goodbye. Your memories are safe."
                )

                break


            print()

            print(result)