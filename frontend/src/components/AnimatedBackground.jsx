import Particles from "react-tsparticles";
import { loadFull } from "tsparticles";

function AnimatedBackground() {

  const particlesInit = async (main) => {
    await loadFull(main);
  };

  return (
    <div style={{
      position: "fixed",
      zIndex: -1,
      width: "100%",
      height: "100%"
    }}>
      <Particles
        init={particlesInit}
        options={{
          fullScreen: false,
          particles: {
            number: { value: 50 },
            color: { value: "#3b82f6" },
            move: { enable: true, speed: 1 }
          }
        }}
      />
    </div>
  );
}

export default AnimatedBackground;
